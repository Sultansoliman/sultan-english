# sultan-english

The English platform for **الصف الثاني الإعدادي – الترم الأول** (Prep 2, Term 1).
The engine is the same as `sultan-history`: same look, same Excel import, same local
storage, same teacher and student roles. What changes is the subject: English text,
six units, English skills with weights, the 2026/2027 English paper in the term exam,
and a listening question type.

## Files

- `index.html` — the app itself (open it from the GitHub Pages link, not from the code view).
- `listening.js` — the six listening sets that ship with the site: one per unit, each
  with its audio path, its script and its three questions. The bank's own listening
  sheet wins when the imported file has one; this file is the fallback.
- `audio/unit-1.mp3` … `audio/unit-6.mp3` and `audio/unit1.mp3` … `audio/unit6.mp3` —
  the same six recordings under both names, referenced by relative path so they load
  straight from Pages with no setup. The bank's listening sheet uses the `unit1.mp3`
  spelling; `listening.js` uses `unit-1.mp3`.
- `english-question-bank-prep2-term1.xlsx` — the revised bank (1278 rows, the
  «الاستماع (Listening)» sheet with six sets, 18 reading passages, 30 dialogues), ready
  to import. An import replaces the questions and never removes the listening sets.

## Lesson summaries (ملخصات الوحدات)

- New section in the app: **📖 Lesson summaries** on the dashboard, or open `#summaries` (unit list) and `#summaries/u1` … `#summaries/u6`.
- One summary per unit, built from the bank's own questions for that unit: a quick overview (counts, skills, page range), the unit's key vocabulary with the book's sentences, grammar examples with their answers, reading questions, the listening set, and writing/dialogue prompts, plus 8 expected questions with model answers.
- Each page carries summary tables (skills distribution, grammar examples) and explanatory figures (bar chart of the skill split, tree of what the unit tests), the book pages the questions came from, and a clean A4 print button.
- Content rule: every word, example and answer comes from the bank (which draws on the student's book); nothing is invented. If a unit has no listening set or no writing prompts, that section is simply not shown.
- Type is larger here and across the app, with a "🔠 خط أكبر" toggle on each summary page.

## Always the latest bank

- Opening the link no longer needs a manual import: the app requests `bank-version.json` with no cache, verifies the SHA-256 of `english-question-bank-prep2-term1.xlsx`, and loads it automatically when the browser has no bank or an older published one.
- A teacher's own imported file is never replaced silently: the dashboard shows "A newer version is published" with a **Check for updates** button instead.
- **After changing the xlsx, regenerate `bank-version.json`**, or readers keep the old bank:

```bash
python3 - <<'PY'
import hashlib,json
f='english-question-bank-prep2-term1.xlsx'
b=open(f,'rb').read()
json.dump({'app':'sultan-english','file':f,'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b),'updated':'2026-12-22'},open('bank-version.json','w'),ensure_ascii=False,indent=1)
PY
```

## Units

1. Unit 1 — Digital life and screen time
2. Unit 2 — Online safety and privacy
3. Unit 3 — Challenges and solutions
4. Unit 4 — Art and creativity
5. Unit 5 — Travel and landmarks
6. Unit 6 — Innovation and inventors

The unit names come from the themes of the bank's own reading passages and dialogues.
Rows whose unit is `Review 1`, `Review 2`, `Module 1`, `Module 2` or `إضافي` are kept
and can be practised, but they are not used to build the term paper.

## Skills and weights

| Skill | Weight |
| --- | --- |
| Listening | 10% |
| Vocabulary | 13% |
| Grammar & Rewriting | 13% |
| Reading & Cloze | 30% |
| Story | 10% |
| Dialogue | 10% |
| Writing | 14% |

The weights follow the marks the paper gives each section, so a balanced session looks
like the paper. The app maps the Arabic skill names in the bank onto these seven.

## The term exam

A full paper in the 2026/2027 English shape: **30 marks, eight questions, two hours**,
in the paper's own order. Nothing is revealed before the paper is submitted.

| Question | Content | Marks |
| --- | --- | --- |
| Q1 | Listening: hear the recording twice, answer three open questions | 3 |
| Q2 | Vocabulary: four multiple-choice items | 4 |
| Q3 | Cloze: four gaps filled from a five-word box | 4 |
| Q4 | Reading: one unseen passage, two multiple-choice items and open questions | 5 |
| Q5 | Story: three questions on the set reader | 3 |
| Q6 | Rewrite: four sentences rewritten with the word in brackets | 4 |
| Q7 | Dialogue: complete the gaps | 3 |
| Q8 | Writing: 90–110 words | 4 |

The paper holds **28 items** even though it is eight questions, because a listening set
carries three questions, a cloze paragraph four gaps and a dialogue three gaps. The term
card shows both numbers.

Objective marks are the multiple-choice items and the cloze: **9 marks (30%)**.
Written marks are the rest: **21 marks (70%)**. The app shows the split it actually
built, so if a bank cannot supply a section the paper says so instead of building a
short paper.

The reading question uses the paper's real split: two multiple-choice items at half a
mark and four open questions at one mark, six items, five marks. Q7 marks the dialogue's
three gaps at one mark each; if a dialogue arrives with four gaps the section still
totals 3 and each gap is worth three quarters.

Written answers are never marked automatically: the app shows the model answer and the
student marks their own answer (full, half or zero), exactly as the history platform
does. That is why the result screen is honest about what it can and cannot mark.

## The listening question

- The bank's «الاستماع (Listening)» sheet is the source when it exists: its audio path,
  its script and its three question/answer pairs. Without that sheet the six sets in
  `listening.js` are used.
- One audio player per set, with **two plays only**, like an exam hall. The button says
  how many plays are left and stops after the second; there is no rewind and no third
  play. The play count is saved with the paper, so a reload does not hand out free plays.
- Three open questions after the recording, one mark each.
- The script sits in the same set and is shown in a **Teacher only** panel. Students
  never see it: the app hides every teacher-only element from a student account.

To add a set without touching the bank, copy a block in `listening.js`, change `id`,
`unit`, `audio`, `script` and `prompts`, and put the new recording in `audio/`. To add
one through the bank, add a row to the listening sheet with its audio path, script and
three question/answer pairs.

## Import

Open the site, press **Update Excel bank**, and choose the bank file. Each sheet's
header row is found automatically, so the title rows above the headers in the reading,
listening and dialogue sheets do no harm. The columns are the same Arabic headers your
English bank already uses (`الرمز`, `الوحدة`, `نوع السؤال`,
`المهارة`, `مستوى الصعوبة`, `نص السؤال`, `(A)`–`(D)`, `الإجابة (حرف)`, `نص الإجابة`,
`الكلمات في الصندوق`, `إجابات مقبولة`). The reading sheet `فهم المقروء (Reading)` and the
dialogue sheet `المحادثات (Dialogues)` are joined by question code, so a passage arrives
with all its questions, and listening rows in the main sheet are read from the listening
sheet instead of being counted twice.

## Where the data lives

Everything is stored in the browser (local storage), the same as the history platform:
the bank, the attempt history, the question statistics and a paper in progress. There is
no cloud project connected, so nothing leaves the device. The student accounts and the
release screen are built in and switch on when a Firebase project is added at the top of
the module script.

## The other platform

`Sultansoliman/sultan-history` is untouched by this repository. This is a separate
project with its own storage keys, so the two banks and the two histories never mix.

## Bank cleanup against the student book (2026-12-22)

- 34 questions added from the book: 8 story-vocabulary items for Units 1, 3 and 4 (identity, passionate, curious, display, inspire, appreciate, explore, freedom), 19 Review 2 items (cloze, MCQ, a reading passage with open questions, six rewrites, story items and a writing task), and 7 items on pages that had no question (28, 33, 34, 37, 43, 74, 85).
- The 20 rows filed under "Module 1" / "Module 2" were moved to the unit their content belongs to; the book has no modules.
- 536 rows carried page numbers outside this 112-page edition (103-296) and had them cleared; 99 rows with no page had one inferred from the question text. The change log sheet records each move.
- The full audit is in `bank-audit.md`.

## Listening from the book (2026-12-22)

- Six new listening sets (B1–B6) carry the book's own audioscripts: Gen Alpha's Digital Life, Staying Safe Online (Web Guardians), Laila's Race, the Youssef interview, A Tour Around Cairo and Ahmed Zewail. Audio: `audio/book-1.mp3` … `audio/book-6.mp3`, one per unit, each with three questions.
- They sit in the `الاستماع (Listening)` sheet next to the six original sets, and are mirrored in `listening.js` so a first visit without the xlsx still gets them. The 18 legacy listening rows in the main sheet were removed: the app reads sets from the listening sheet only.

## Unit objectives checklist (2026-12-22)

- Every unit summary opens with that unit's objectives page from the student book, as a checklist the student ticks off; the counter shows progress and the ticks are kept in the browser (localStorage, one key per unit).

## The term exam shows nothing until it is submitted (2026-12-22)

- The listening script used to be rendered inside the exam question, so a teacher account (and any account that could switch to the teacher role) could open it mid-paper and read the answers. It is no longer rendered in the exam; `#exam .teacher-only` is also hidden by CSS as a second guard. The script stays available in practice and in the bank.
- Checked live: during a paper there is no model answer, no correction, no score and no script; the result, per-section marks and model answers appear only after Submit.

## Source edition: 2026/2027 student book (checked 2026-12-22)

- The summaries and the bank were first built from the 112-page term-1 file on the ministry server (`.../2026/Prepratory/Prepratory2/Term1/StudentBook/English_Prp2_Tr1.pdf`). The ministry also publishes the 2026/2027 edition at `.../2026_2027/Prepratory/Prepratory2/Term1/StudentBook/English_language_prep2_t1.pdf`: 114 pages, a scan dated 17 August 2026.
- Compared page by page after OCR: the units, their order, the printed page numbers (Unit 1 p13, Unit 2 p27, Unit 3 p41, Review 1 p55, Unit 4 p58, Unit 5 p72, Unit 6 p87, Review 2 p100) and the audioscripts are the same text. The two extra pages are a new **Glossary** (pp. 108–112) that replaces the Notes pages.
- So no summary text or bank question had to change; the app now credits the 2026/2027 edition and points each unit's vocabulary to the book's own glossary. Two definitions were aligned to the glossary wording: `setting` (Unit 2) and `mysterious` (Unit 5).

## Accounts (cloud mode)

The app ships with `FB_CFG=null`, which keeps it in local mode: no login, everything saved in the browser.
To switch accounts on, paste the five values of the Firebase project into `FB_CFG` in the module script near the end of `index.html`:

```js
const FB_CFG={apiKey:"…",authDomain:"….firebaseapp.com",projectId:"…",storageBucket:"….appspot.com",messagingSenderId:"…",appId:"…"};
```

What the project needs, once:

1. Authentication → Sign-in method → Email/Password → Enable.
2. Firestore Database → create the database.
3. Firestore Database → Rules → paste `firestore.rules` from this repo → Publish.
4. Open the site. Nobody is signed in and the project has no accounts yet, so the first screen is
   "First run: create the teacher account". That account becomes the teacher and is marked in `meta/setup`.
   From then on the same screen is a normal sign-in.

One project serves the English and the Studies app. `APP_NS` is `en` here and `ss` there, so the banks and
the progress live in `banks_en`/`progress_en` and `banks_ss`/`progress_ss`. `users` is shared, and the sign-in
email is `username@sultan.app` in both apps — keep `MAIL_DOMAIN` identical in both, or the same username
would become two different accounts.

The teacher's Students screen creates the student accounts (one line each: `name , username , password`) and
shows each student's number of tests and average. The Release screen decides which units a student can see.

## Paper shape against the reference book (2026-12-25)

The student's reference book, *ALADWA A Gem English, English for Preparatory Schools, Second Preparatory, First Term 2027*, was read section by section (all six Al-Adwaa unit tests, the three Module Question Banks, both Reviews and the end-of-unit blocks) and compared with the paper the app builds.

- **Section instructions.** Every paper section now shows the book's own instruction line above its items, word for word: "Listen to the text and answer the following questions:", "Choose the correct answer from a, b, c, or d:", "Read and complete the text with the words in the box:", "Read the following text, then answer the questions:", "Answer the following questions:", "Rewrite the following sentences using the word(s) in brackets:", "Complete the following dialog:", "Write a text of ONE HUNDRED (100) words on:".
- **Story: four true/false statements restored.** The 51 story true/false items shelved in the bank's «المؤجلة والمحذوفة» sheet were shelved with the reason "story true/false is off-format for the 2026/2027 paper". The book uses four true/false items in the story section of every unit test, so that reason no longer holds and the decision was reversed on the student's instruction (2026-12-25). The statements ship in `story-tf.js`, unchanged, with the answers the bank carried before they were shelved (bank revision 92908a0) rather than answers written again. The bank file itself is untouched.
- **Listening: two multiple-choice items added.** The book's listening section is two multiple-choice items and then three open questions. Each of the twelve listening sets now carries two multiple-choice items written against its own script; every correct answer is stated in the script and every distractor is contradicted by it. They live in `listening.js`.
- **Marks unchanged.** Q1 stays 3 marks (two multiple-choice at half a mark each, then the three open questions taking the remaining two) and Q5 stays 3 (four true/false at a quarter mark each, then two open questions at a mark each). The paper is still 30 marks over 21 items, and the dialogue section is still three gaps, as the student asked.
- **What the book does not have.** It prints no mark values and no answer key anywhere, so its sections cannot corroborate or contradict our marks; and it has no "correct the word", matching or ordering section. The bank has no «التفسير» column at all, so the app's "Why:" line never appears; explanations would have to be written into the bank, and none were invented here.

## Deliberately left alone (2026-12-25)

- **Custom-test marks presets.** The exam page's custom-test presets still read "20 marks — 13 questions (30% objective / 70% written)" and the same 30/70 for 40 and 60. That is the custom-test weighting, a separate feature from the term paper, which was set to 10 marks objective and 20 written (33% / 67%). Moving the presets to that split would be a change of intent rather than a correction, so they stay as they are. Do not "fix" them to match the term card.
- **One guillemet pair in the bank.** A writing prompt in the bank reads «يوم في حياة مراهق من Gen Alpha». It is the bank's own wording, a single pair with nothing nested inside it, and it stays.

## Grading open answers, and the bank's reading answers (2026-12-29)

- **An open written answer is never scored by the app.** Reading open questions, story
  questions, rewrites and writing start *unmarked*: they show `—` instead of a score, they
  add nothing to the total, and the result card says how many marks are still to be marked
  ("14 marks still to be marked by you (11 open answers). The number above counts only the
  16 marks that are marked, so it is not your final score."). The student marks each one
  Full / Half / Zero, and can put it back to *Not marked*. The history and the dashboard
  follow the same rule: a term paper is recorded as `score/marked`, with the pending marks
  named.
- **One exception, because it is not a judgement call:** an answer identical to the model
  (ignoring case, punctuation and extra spaces) is full marks on its own. The row says
  "Your answer is the same as the model — full marks". `RW185` ("No student is better than
  Ahmed in the class." → "Ahmed is the best student in the class.") is the case that
  exposed this: identical text must never score zero.
- **A close answer gets a hint, not a mark:** «إجابتك قريبة من النموذج — your answer is close
  to the model.» appears when the words of the answer cover half or more of the model's
  content words. Nothing is added to the score from it.
- **A reading question that carries options is a multiple-choice item again.** 48 of the
  bank's 120 reading questions are multiple choice, but the paper and the practice page
  drew a text box for them and graded the typed text by word overlap — that is where the
  `0.25/0.5` on a reading question came from. Both now render the four choices and mark
  the chosen letter.
- **Model answers for the 72 open reading questions are full sentences.** 44 of them were
  fragments ("Tokyo.", "A small notebook.", "By train or by hiking the famous Inca Trail.")
  and are now sentences a student can compare against, using only the words of their own
  passage. None of the answers' content changed.
- **Three questions asked what their passage does not answer.** `RC011-Q6` asked for
  "imagination, patience and effort" — the passage lists steps and ends on positive impact,
  so it now asks "What should you do when your model works well?" (key: share it with
  others). `RC013-Q6` asked why the students thought the challenge was impossible (never
  stated) and now asks how much phone time earned a sticker. `RC007-Q4`'s key added "wood
  and clay", which the passage never mentions. Two multiple-choice items were corrected the
  same way: `RC003-Q2` claimed "careless" was in the passage (only "careful" is), and
  `RC015-Q1`'s key said Omar "felt discouraged", which the text never says.
- **Nine `-ure` questions added** to the word-formation skill, `MCQ0741`–`MCQ0749`, spread
  over Units 1–6: future, picture, please→pleasure, culture, nature, adventure, treasure,
  fail→failure, mix→mixture. The base words are ones the bank already carries from the book
  (`press→pressure`, `MCQ0201`, was the only `-ure` item before). Every key is `-ure`; the
  distractors are the other noun suffixes the skill already uses. Their book page is left
  blank rather than guessed.
- Bank version: `bf9600ea…`, 1311 questions (1302 + the nine).

## Every rewrite says which transformation it wants (2026-12-29)

- The rewrite section gives the student a word in brackets and expects one change. Where the
  bracket only named a verb form, the item admitted two correct sentences and the key could
  only accept one. `RW055` was the reported case: "Egypt exports a lot of products to many
  countries. (exported)" — "Egypt exported a lot of products…" is a correct rewrite that the
  key ("A lot of products are exported…") marks wrong.
- **The passive items now carry the passive in the bracket**, so the active reading is gone:
  `RW055` → "(are exported)", `RW061` → "(are explained)", `RW082` → "(are used)". The other
  32 passive items already forced it with the auxiliary ("is eaten", "should be", "can be",
  "are made"), with the object as the bracket ("Fresh fruits", "Crops", "A gift", "The poor",
  "Videos _____") or with "by" / "by mom".
- **`RW221` was deleted**: it was the same sentence as `RW055` with the correct bracket, added
  as a second copy, and two copies of one sentence could land in the same paper.
- Three items had damaged text and are clean: `RW078` and `RW083` carried a stray "—_", and
  `RW128` carried a stray "f" before the bracket.
- `RW095`'s bracket read "(yesterday's evening)", which is not English; it now reads
  "(yesterday evening)", the form the key uses.
- The rest of the 221 bracketed rewrites (connectors: if, although, when, while, so, because,
  as, but, despite, because of; time markers: now, last, yesterday, during, at the moment,
  these days, right now; comparison: less, more, most) each name the single change the key
  makes, and the bare "are" items (`RW039`, `RW041`, `RW005`, `RW047`) are the present
  continuous ones the key builds, not passives.
- The 127 "Rewrite the following sentence correctly" rows are a different task (find and fix
  the error) and were not touched.
- Bank version: `1caaf374…`, 1310 questions.

## Preposition items keep their object (2026-12-29)

- `MCQ0431` read "I believe _____ and my ability to succeed in my project." — the blank was the
  preposition and its object ("myself") was missing, so the sentence had nothing for "in" to
  govern. It now reads "I believe _____ myself and my ability to succeed in my project." with
  the same four options and the key "in".
- The 58 preposition items were read one by one for the same defect. Five more were broken:
  `MCQ0081` "Careful _____ you post…" (ungrammatical with every option) → "Be careful _____ what
  you post…", key "about" unchanged; `MCQ0212` "Amr is sure _____ answer…" → "…sure _____ the
  answer…"; `MCQ0015` "technology_____ Very young age" → "technology _____ a very young age";
  `MCQ0196` got the missing space before its blank; `MCQ0565` had "connec" for "connect".
- The other 52 are sound: the blank always has its object, or it is an adverb particle with a
  complete sentence around it (`MCQ0719` "brings people _____ together", `MCQ0112` "make _____ up
  funny stories").
- Bank version: `803e979f…`, 1310 questions.

## The listening question is drawn from all twelve sets (2026-12-29)

- The paper took its listening set with the same "fewest marks so far" rule the other
  sections use. At that point in the build every unit carried zero marks, so the rule always
  returned the first unit — Unit 1 — and the paper opened with the same recording (L001
  "Screen time" or its book twin B1) every time.
- The set is now drawn at random from all twelve (L001–L006 from `listening.js` and B1–B6
  from the book), and the set the last paper used is stored in `localStorage`
  (`en_exam_last_listen`) and skipped, so two papers in a row never open with the same
  recording. The chosen set still counts its unit's three marks, so the rest of the paper
  stays balanced, and the audio path, script and question pairs travel with the set.
- Checked with the page code: 40 builds produced all 12 sets; 12 papers started one after
  another had no consecutive repeat; every paper still totals 30 marks.

## Batch repair of broken items (2026-12-29)

An independent audit of the served bank found items that could not be answered as written.
All were repaired in place, keeping every key and every option that was sound.

- **Nine stems that had lost a word** (no subject, no connector, no preposition):
  `MCQ0506` "She _____ many challenges…" (no subject); `MCQ0522` "They _____ a party this
  weekend…"; `MCQ0523` "In my _____, it's okay…" (was "_____ , it's okay" with the "In my"
  gone); `MCQ0402` "His bedroom was so _____ that…" (the stem read "was 50 _____"); `MCQ0427`
  "Zewail's _____ of the femtosecond…"; `MCQ0387` "…sharks' _____, so they never go
  swimming…"; `MCQ0301` "…the friends respected each other's thoughts." (the blank was the
  answer, so the question had no gap and "each" was missing); `MCQ0583` "The place had a
  sense of _____: it was so calm and quiet inside."; `MCQ0257` "This painting shows the
  artist's creative ideas…" ("petriniig" was garbage, and option B "taney" became "tiny" —
  the only place in this pass where an option had to be replaced, and the original word
  cannot be recovered).
- **Two corrupted option sets**: `MCQ0029` option D was "guide express our feelings." (two
  rows merged) and the stem said "shouim" for "should"; `MCQ0045` option A was "tease oO" and
  the stem said "advised he to". Both stems and options are clean now.
- **Three stem typos**: `MCQ0111` "in the darks sky", `MCQ0149` "advised het", `MCQ0292`
  "Many student".
- **Sixteen stems with broken quotation marks** in the prefix/suffix family — `MCQ0008`,
  `0012`, `0093`, `0102`, `0103`, `0132`, `0142`, `0155`, `0156`, `0363`, `0395`, `0462`,
  `0468`, `0514`, `0531`, `0593` — all now read with one clean pair of quotes, e.g. 'The
  antonym of the word "encourage" is _____.' A sweep of the whole bank finds no stem left
  with an odd number of double quotes.
- **`RC015-Q1`**: the key and option B say "His legs hurt and his friends were faster than
  him." but the model-answer field still said "He felt discouraged after finishing last."
  Both sheets now carry the key's wording.
- Bank version: `2203533c…`, 1310 questions.
