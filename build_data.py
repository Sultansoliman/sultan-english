#!/usr/bin/env python3
# Build data.js for sultan-english (Prep 2 English) from the app's own sources:
#   summaries-data.js (unit summaries: grammar, terms, objectives, story Q&A)
#   listening.js (12 listening sets)
#   story-tf.js (48 story true/false)
#   english-question-bank-prep2-term1.xlsx (1310 questions)
import os, json, re, html, sys
import openpyxl

ROOT = os.path.dirname(os.path.abspath(__file__))

def esc(s):
    return html.escape(str(s or ''), quote=False)

def rich(s):
    # the app's own mini markup: [[ltr]]..[[/ltr]] / [[rtl]]..[[/rtl]]
    s = esc(s)
    s = s.replace('[[ltr]]', '<span dir="ltr">').replace('[[/ltr]]', '</span>')
    s = s.replace('[[rtl]]', '<span dir="rtl">').replace('[[/rtl]]', '</span>')
    return s

def ar(n):
    return str(n).translate(str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩'))

# ---------- read the app's js data files ----------
def load_js(path, var):
    import subprocess
    code = ("global.window={};require(%r);process.stdout.write(JSON.stringify(window.%s))" % (path, var))
    out = subprocess.run(['node', '-e', code], capture_output=True, text=True)
    if out.returncode != 0:
        raise SystemExit(out.stderr[:2000])
    return json.loads(out.stdout)

SUM = load_js(f'{ROOT}/summaries-data.js', 'SUMMARIES')
LISTEN = load_js(f'{ROOT}/listening.js', 'LISTENING_SETS')
STORY_TF = load_js(f'{ROOT}/story-tf.js', 'STORY_TF')

# ---------- question bank ----------
wb = openpyxl.load_workbook(f'{ROOT}/english-question-bank-prep2-term1.xlsx', read_only=True)
ws = wb['بنك الأسئلة']
rows = list(ws.iter_rows(values_only=True))
hdr = rows[0]
C = {h: i for i, h in enumerate(hdr) if h}

def cell(r, k):
    v = r[C[k]] if k in C else None
    if v is None:
        return ''
    if isinstance(v, float) and v == int(v):
        v = int(v)
    return str(v).strip()

data = [r for r in rows[1:] if r and cell(r, 'الرمز')]

UNIT_NUM = {'Unit 1': 1, 'Unit 2': 2, 'Unit 3': 3, 'Unit 4': 4, 'Unit 5': 5, 'Unit 6': 6}

def unit_of(s):
    s = (s or '').strip()
    if s in UNIT_NUM:
        return UNIT_NUM[s]
    m = re.match(r'Unit\s*(\d)', s)
    if m:
        return int(m.group(1))
    return 0  # Review 1 / Review 2 / إضافي: no unit

def page_of(r):
    p = cell(r, 'صفحة الكتاب')
    if p:
        try:
            return int(float(p))
        except ValueError:
            return ''
    return ''

LETTERS = 'ABCD'

# ---- lesson routing per unit ----
# 1 = المفردات   2 = القاعدة   3 = القراءة والاستماع   4 = القصة والكتابة
VOCAB_SKILLS = {'المفردات في السياق', 'المترادفات والأضداد', 'البادئات واللواحق وتكوين الكلمات',
                'حروف الجر والتراكيب'}
GRAMMAR_SKILLS = {'الأزمنة', 'المبني للمجهول', 'المقارنة والتفضيل', 'أدوات الربط',
                  'الجمل الشرطية', 'المصدر والـ-ing'}

def lesson_of(r):
    sec = cell(r, 'القسم')
    gen = cell(r, 'المهارة العامة')
    skill = cell(r, 'المهارة')
    if sec in ('reading', 'cloze', 'dialogue'):
        return 3
    if sec == 'story':
        return 4
    if sec == 'writing':
        return 4
    if sec in ('rewrite', 'correct_word'):
        return 2
    if sec == 'vocabulary':
        return 1 if (gen == 'المفردات' or skill in VOCAB_SKILLS) else 2
    if gen == 'المفردات' or skill in VOCAB_SKILLS:
        return 1
    if gen == 'القواعد' or skill in GRAMMAR_SKILLS:
        return 2
    return 2

def clean_stem(s):
    s = re.sub(r'\s+', ' ', str(s or '')).strip()
    return s

Q = []   # objective
E = []   # essay
CLOZE = []      # one entry per cloze paragraph: {u,p,q,box,ans:[{n,a}]}
DIALOGUES = []  # one entry per dialogue
READING = []    # one entry per passage: {u,p,passage,mcqs:[],opens:[]}
REWRITE = []    # essay pool for Q6
WRITING = []    # essay pool for Q8
READING_BY_CODE = {}

def add_q(kind, u, l, stem, page, extra):
    q = {'t': kind, 'u': u, 'l': l, 'q': stem}
    q.update(extra)
    if page:
        q['p'] = page
    Q.append(q)

def split_numbered(ans_text):
    """'(1) digital (2) create' -> {1:'digital',2:'create'}"""
    out = {}
    for m in re.finditer(r'\((\d+)\)\s*(.*?)(?=\s*\(\d+\)\s*|$)', ans_text, re.S):
        out[int(m.group(1))] = m.group(2).strip()
    return out

skip = {'المؤجلة والمحذوفة'}
n_skip = 0
for r in data:
    code = cell(r, 'الرمز')
    sec = cell(r, 'القسم')
    qtype = cell(r, 'نوع السؤال')
    stem = clean_stem(cell(r, 'نص السؤال'))
    answer_text = cell(r, 'نص الإجابة')
    page = page_of(r)
    u = unit_of(cell(r, 'الوحدة'))
    l = lesson_of(r)
    reason = clean_stem(cell(r, 'ملاحظات المراجعة')) if False else ''
    if not stem:
        n_skip += 1
        continue

    has_mcq_shape = 'اختيار من متعدد' in qtype
    opts = [cell(r, '(A)'), cell(r, '(B)'), cell(r, '(C)'), cell(r, '(D)')]
    letter = cell(r, 'الإجابة (حرف)').upper()[:1]

    if has_mcq_shape and all(opts) and letter in LETTERS:
        add_q('mcq', u, l, esc(stem), page, {'o': [esc(o) for o in opts], 'a': LETTERS.index(letter)})
        if sec == 'reading':
            code = cell(r, 'رمز القطعة')
            if code:
                grp = READING_BY_CODE.get(code)
                if grp is None:
                    grp = {'u': u, 'p': page, 'passage': esc(cell(r, 'نص القطعة')),
                           'mcqs': [], 'opens': []}
                    READING_BY_CODE[code] = grp
                    READING.append(grp)
                grp['mcqs'].append({'q': esc(stem), 'o': [esc(o) for o in opts],
                                    'a': LETTERS.index(letter)})

    elif sec == 'cloze':
        box = cell(r, 'الكلمات في الصندوق')
        ans = split_numbered(answer_text)
        gaps = sorted(ans)
        if not gaps:
            n_skip += 1
            continue
        CLOZE.append({'u': u, 'p': page, 'q': esc(stem), 'box': box,
                      'ans': [{'n': g, 'a': ans[g]} for g in gaps]})
        for g in gaps:
            a = ans[g]
            head = ('<div class="qbox">صندوق الكلمات: <b>' + esc(box) + '</b></div>') if box else ''
            add_q('fill', u, l, head + '<div class="qpass">' + esc(stem) + '</div>'
                  + '<div class="qask">اكتب كلمة الفراغ (' + ar(g) + ')</div>', page,
                  {'f': [a], 'ans': a})

    elif sec == 'dialogue':
        ans = split_numbered(answer_text)
        gaps = sorted(ans)
        if not gaps:
            n_skip += 1
            continue
        DIALOGUES.append({'u': u, 'p': page, 'q': esc(stem),
                          'ans': [{'n': g, 'a': ans[g]} for g in gaps]})
        for g in gaps:
            a = ans[g]
            add_q('fill', u, l, '<div class="qpass">' + esc(stem) + '</div>'
                  + '<div class="qask">اكتب الفراغ (' + ar(g) + ')</div>', page,
                  {'f': [a], 'ans': a})

    elif qtype == 'تصحيح الكلمة بين القوسين':
        if not answer_text:
            n_skip += 1
            continue
        add_q('fill', u, l, esc(stem), page, {'f': [answer_text], 'ans': answer_text})

    elif answer_text:
        passage = cell(r, 'نص القطعة')
        item = {'u': u, 'l': l, 'q': esc(stem), 'a': esc(answer_text)}
        if passage:
            item['passage'] = esc(passage)
        if page:
            item['p'] = page
        E.append(item)
        if sec == 'rewrite':
            REWRITE.append(item)
        elif sec == 'writing':
            WRITING.append(item)
        if sec == 'reading' and passage:
            code = cell(r, 'رمز القطعة') or ('P' + str(len(READING)))
            grp = READING_BY_CODE.get(code)
            if grp is None:
                grp = {'u': u, 'p': page, 'passage': esc(passage), 'mcqs': [], 'opens': []}
                READING_BY_CODE[code] = grp
                READING.append(grp)
            grp['opens'].append({'q': esc(stem), 'a': esc(answer_text)})

STORY = {'tf': [], 'open': []}
for r in data:
    if cell(r, 'القسم') != 'story':
        continue
    if cell(r, 'نوع السؤال') == 'أسئلة القصة المقالية' and cell(r, 'نص الإجابة'):
        STORY['open'].append({'q': esc(clean_stem(cell(r, 'نص السؤال'))), 'a': esc(cell(r, 'نص الإجابة')),
                              'u': unit_of(cell(r, 'الوحدة'))})

# ---- story true/false from story-tf.js ----
for it in STORY_TF:
    u = unit_of(it.get('unit', ''))
    Q.append({'t': 'tf', 'u': u, 'l': 4, 'q': esc(it['text']), 'a': bool(it['answer'])})
    STORY['tf'].append({'q': esc(it['text']), 'a': bool(it['answer']), 'u': u})

# ---------- units & lessons ----------
GRAMMAR_TITLE = {}
units = []
for s in SUM:
    n = s['unit']
    title_ar = re.sub(r'^الوحدة\s*\d+\s*—\s*', '', s['fullTitle']).strip()
    units.append({'n': n, 'title': title_ar, 'en': s['title'], 'pages': s['pages'], 'sum': s})

def rule_card(it):
    if isinstance(it, str):
        return '<div class="rcard"><div class="rexp">' + rich(it) + '</div></div>'
    if it is None:
        return ''
    h = '<div class="rcard">'
    if it.get('exp'):
        h += '<div class="rexp">' + rich(it['exp']) + '</div>'
    if it.get('f'):
        h += '<div class="rchip"><span class="rtag">صيغة</span><span class="rbody" dir="ltr">' + rich(it['f']) + '</span></div>'
    if it.get('ex'):
        h += '<div class="rchip rex"><span class="rtag">مثال</span><span class="rbody" dir="ltr">' + rich(it['ex']) + '</span></div>'
    return h + '</div>'

def table_html(t):
    head = ''.join('<th>' + rich(c) + '</th>' for c in (t.get('head') or []))
    body = ''.join('<tr>' + ''.join('<td>' + rich(c) + '</td>' for c in row) + '</tr>'
                   for row in (t.get('rows') or []))
    return ('<div class="figcap">' + esc(t.get('title', '')) + '</div>'
            '<div class="tblwrap"><table><thead><tr>' + head + '</tr></thead><tbody>' + body + '</tbody></table></div>')

def listen_sets_for(n):
    out = []
    for st in LISTEN:
        uu = st.get('unit', '')
        if unit_of(uu) == n:
            out.append(st)
    return out

def passages_for(n):
    seen = {}
    for r in data:
        if cell(r, 'القسم') != 'reading':
            continue
        if unit_of(cell(r, 'الوحدة')) != n:
            continue
        code = cell(r, 'رمز القطعة')
        text = cell(r, 'نص القطعة')
        if code and text and code not in seen:
            seen[code] = text
    return list(seen.items())

def story_items(n):
    out = []
    for r in data:
        if cell(r, 'القسم') != 'story':
            continue
        if unit_of(cell(r, 'الوحدة')) != n:
            continue
        if cell(r, 'نوع السؤال') == 'أسئلة القصة المقالية':
            out.append((clean_stem(cell(r, 'نص السؤال')), cell(r, 'نص الإجابة')))
    for qa in (SUM[n - 1].get('questions') or []):
        out.append((qa['q'], qa['a']))
    # de-duplicate on the question text
    seen, res = set(), []
    for q, a in out:
        k = q.strip().lower()
        if k in seen:
            continue
        seen.add(k)
        res.append((q, a))
    return res

def writing_items(n):
    out = []
    for r in data:
        if cell(r, 'القسم') != 'writing':
            continue
        if unit_of(cell(r, 'الوحدة')) != n:
            continue
        out.append(clean_stem(cell(r, 'نص السؤال')))
    return out

def count_obj(u, l):
    return sum(1 for q in Q if q.get('u') == u and q.get('l') == l)

WORDS = ['', 'الأولى', 'الثانية', 'الثالثة', 'الرابعة', 'الخامسة', 'السادسة']

LESSON_TITLES = {
    1: ('المفردات والمصطلحات', 'Vocabulary'),
    2: ('القاعدة', 'Language in Use'),
    3: ('القراءة والاستماع', 'Reading & Listening'),
    4: ('القصة والكتابة', 'Story & Writing'),
}

units_out = []
for un in units:
    n = un['n']
    s = un['sum']
    lessons = []
    for ln in (1, 2, 3, 4):
        lt, le = LESSON_TITLES[ln]
        h = ''
        chips = []
        if ln == 1:
            if s.get('objectives'):
                h += '<h2><span class="n">أ</span> أهداف الوحدة من الكتاب</h2><div class="self"><ul>'
                h += ''.join('<li>' + esc(o) + '</li>' for o in s['objectives']) + '</ul></div>'
            if s.get('terms'):
                h += '<h2><span class="n">ك</span> أهم كلمات الوحدة</h2><table><thead><tr><th>English</th><th>بالمصري</th></tr></thead><tbody>'
                h += ''.join('<tr><td class="en">' + esc(t['t']) + '</td><td>' + rich(t['d']) + '</td></tr>' for t in s['terms'])
                h += '</tbody></table>'
                chips.append(ar(len(s['terms'])) + ' كلمة')
            h += '<div class="foot">المفردات من كتاب الطالب، صفحات ' + esc(s['pages']) + '، ومن مسرد الكتاب (Glossary) ص ١٠٨–١١٢.</div>'
        elif ln == 2:
            for sec in s.get('sections') or []:
                h += '<h2><span class="n">ق</span> ' + esc(sec['h']) + '</h2>'
                items = [it for it in (sec.get('items') or [])]
                h += '<div class="rules">' + ''.join(rule_card(it) for it in items) + '</div>'
            for t in (s.get('tables') or []):
                h += table_html(t)
            chips.append('قاعدة الوحدة')
        elif ln == 3:
            sets = listen_sets_for(n)
            if sets:
                h += '<h2><span class="n">س</span> الاستماع</h2><div class="lead">كل تسجيل بيتسمع مرتين في الامتحان. دي تسجيلات الوحدة من الكتاب.</div>'
                for st in sets:
                    h += ('<div class="card"><div class="k">' + esc(st.get('title', '')) + ' — ص؟</div>'
                          '<audio controls preload="none" src="' + esc(st['audio']) + '" style="width:100%;margin-top:6px"></audio>'
                          '<div class="m" style="font-size:12.5px;color:#64748b;margin-top:6px">' + esc(st.get('question', '')) + '</div></div>')
                chips.append(ar(len(sets)) + ' تسجيل')
            ps = passages_for(n)
            if ps:
                h += '<h2><span class="n">ق</span> قطع القراءة</h2><div class="lead">دي القطع اللي عليها أسئلة القراءة في بنك الأسئلة. اقرأها الأول، وبعدين حل أسئلة الدرس.</div>'
                for code, text in ps:
                    h += ('<details class="card"><summary style="cursor:pointer;font-weight:900;color:#075A5C">'
                          + esc(code) + ' — افتح القطعة</summary><div style="margin-top:8px;line-height:2;font-size:14px">'
                          + esc(text) + '</div></details>')
                chips.append(ar(len(ps)) + ' قطعة')
        else:
            st = story_items(n)
            if st:
                h += '<h2><span class="n">ق</span> أسئلة القصة بإجاباتها النموذجية</h2>'
                h += ''.join('<div class="card"><div class="k">' + esc(q) + '</div><div class="m" style="font-size:13px;line-height:1.9;margin-top:4px">'
                             + esc(a) + '</div></div>' for q, a in st)
                chips.append(ar(len(st)) + ' سؤال قصة')
            w = writing_items(n)
            if w:
                h += '<h2><span class="n">ك</span> موضوعات الكتابة</h2><div class="acts">'
                h += ''.join('<div style="margin-bottom:8px">' + esc(x) + '</div>' for x in w) + '</div>'
                chips.append(ar(len(w)) + ' موضوع كتابة')
        nobj = count_obj(n, ln)
        chips.insert(0, ar(nobj) + ' سؤال')
        lid = 'u%dl%d' % (n, ln)
        title = lt if ln != 2 else ('القاعدة: ' + re.sub(r'^القاعدة:\s*', '', (s['sections'][0]['h'] if s.get('sections') else lt)).split('(')[0].strip())
        lessons.append({
            'id': lid, 'n': ln, 'unit': n, 'title': title, 'en': le,
            'unitKicker': 'الوحدة ' + WORDS[n] + ' · ' + un['title'],
            'pages': 'ص ' + s['pages'],
            'chips': ''.join('<span>' + c + '</span>' for c in chips),
            'video': '',
            'html': h,
        })
    units_out.append({'id': 'u%d' % n, 'n': n, 'title': un['title'], 'en': un['en'],
                      'pages': s['pages'], 'lessons': lessons})

# ---------- term paper spec ----------
listen_out = []
for st in LISTEN:
    listen_out.append({'unit': unit_of(st.get('unit', '')), 'title': st.get('title', ''),
                       'audio': st['audio'], 'q': st.get('question', ''),
                       'mcqs': [{'text': m['text'], 'options': m['options'], 'answer': m['answerIndex']}
                                for m in (st.get('mcqs') or [])],
                       'prompts': [{'text': p['text'], 'answers': p.get('answers', [])}
                                   for p in (st.get('prompts') or [])]})

SUBJECT = {
    'key': 'english-prep2',
    'title': 'إنجليزي تانية إعدادي',
    'sub': 'شرح كل وحدة من كتاب الوزارة بالمصري، مع اختبارات وتقدم على جهازك. من غير حساب ولا تسجيل دخول.',
    'book': 'English — الصف الثاني الإعدادي، الترم الأول ٢٠٢٦/٢٠٢٧',
    'passPct': 80,
    'bankNote': ar(len(Q) + len(E)) + ' سؤال بكل الأنواع',
    'examNote': 'الامتحان الرسمي ٣٠ درجة',
    'examChip': '٣٠',
    'homeExam': 'الامتحان الرسمي على ورقة الوزارة — ٣٠ درجة في ساعتين',
    'legacy': dict([('#summaries', '#/'), ('#dashboard', '#/'), ('#exam', 'exam.html'),
                    ('#quiz', 'bank.html')]
                   + [('#summaries/u%d' % n, '#/l/u%dl1/exp' % n) for n in range(1, 7)]),
    'units': units_out,
    'Q': Q,
    'E': E,
    'listen': listen_out,
    'cloze': CLOZE,
    'dialogues': DIALOGUES,
    'reading': READING,
    'story': STORY,
    'rewrite': REWRITE,
    'writing': WRITING,
    'paper': {
        'minutes': 120,
        'total': 30,
        'title': 'الامتحان الرسمي — إنجليزي تانية إعدادي، الترم الأول',
        'sections': [
            {'kind': 'listen', 'marks': 3, 'mcqMarks': 0.5, 'openMarks': 2.0 / 3},
            {'kind': 'mcq', 'marks': 4, 'count': 4, 'pool': 'vocab', 'instr': 'Choose the correct answer from a, b, c, or d:'},
            {'kind': 'cloze', 'marks': 4, 'count': 4, 'instr': 'Read and complete the text with the words in the box:'},
            {'kind': 'reading', 'marks': 5, 'mcqMarks': 0.5, 'openMarks': 1},
            {'kind': 'story', 'marks': 3, 'mcqMarks': 0.25, 'openMarks': 1},
            {'kind': 'essay', 'marks': 4, 'count': 4, 'pool': 'rewrite', 'instr': 'Rewrite the following sentences using the word(s) in brackets:'},
            {'kind': 'dialogue', 'marks': 3, 'count': 3},
            {'kind': 'essay', 'marks': 4, 'count': 1, 'pool': 'writing', 'instr': 'Write a text of ONE HUNDRED (100) words on:'},
        ],
    },
}

out = ('/* بيانات المادة — تتولد من build_prep2.py. عدّل في المصدر مش هنا. */\n'
       'window.SUBJECT = ' + json.dumps(SUBJECT, ensure_ascii=False, separators=(',', ':')) + ';\n')
open('data.js', 'w', encoding='utf-8').write(out)

print('units', len(units_out), 'lessons', sum(len(u['lessons']) for u in units_out))
print('Q', len(Q), 'E', len(E), 'skipped rows', n_skip, 'listen sets', len(listen_out))
print('cloze', len(CLOZE), 'dialogues', len(DIALOGUES), 'reading', len(READING),
      'story tf/open', len(STORY['tf']), len(STORY['open']), 'rewrite', len(REWRITE), 'writing', len(WRITING))
from collections import Counter
print('Q types', Counter(q['t'] for q in Q))
print('per lesson', Counter((q['u'], q['l']) for q in Q))
print('bytes', len(out))
