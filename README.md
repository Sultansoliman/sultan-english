# sultan-english

The English platform for **الصف الثاني الإعدادي – الترم الأول** (Prep 2, Term 1).
The engine is the same as `sultan-history`: same look, same Excel import, same local
storage, same teacher and student roles. What changes is the subject: English text,
six units, English skills with weights, the 2026/2027 English paper in the term exam,
and a listening question type.

## Files

- `index.html` — the app itself (open it from the GitHub Pages link, not from the code view).
- `listening.js` — the six listening sets: one per unit, each with its audio path, its
  script and its three questions.
- `audio/unit-1.mp3` … `audio/unit-6.mp3` — the recordings, referenced by relative path
  from `listening.js`, so they load straight from Pages with no setup.
- `english-question-bank-prep2-term1.xlsx` — a snapshot of the question bank on
  22 December 2026 (1219 rows plus 12 dialogues and 72 reading sub-questions), for the
  first import. Import the revised bank from the Google Sheet when it is ready; an
  import replaces the bank and never removes the listening sets.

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

Objective marks are the multiple-choice items and the cloze: **9 marks (30%)**.
Written marks are the rest: **21 marks (70%)**. The app shows the split it actually
built, so if a bank cannot supply a section the paper says so instead of building a
short paper.

Your dialogues carry four gaps, so Q7 marks them at three quarters of a mark each and
still totals 3. The reading question uses two multiple-choice items at half a mark and
open questions at one mark; when a passage has three open questions the last one takes
the remaining marks, so the section lands exactly on 5.

Written answers are never marked automatically: the app shows the model answer and the
student marks their own answer (full, half or zero), exactly as the history platform
does. That is why the result screen is honest about what it can and cannot mark.

## The listening question

- One audio player per set, with **two plays only**, like an exam hall. The button says
  how many plays are left and stops after the second; there is no rewind and no third
  play. The play count is saved with the paper, so a reload does not hand out free plays.
- Three open questions after the recording, one mark each.
- The script sits in the same set and is shown in a **Teacher only** panel. Students
  never see it: the app hides every teacher-only element from a student account.

To add a set, copy a block in `listening.js`, change `id`, `unit`, `audio`, `script` and
`prompts`, and put the new recording in `audio/`. Keep the audio a relative path such as
`audio/unit-7.mp3`.

## Import

Open the site, press **Update Excel bank**, and choose the bank file. The columns are
the same Arabic headers your English bank already uses (`الرمز`, `الوحدة`, `نوع السؤال`,
`المهارة`, `مستوى الصعوبة`, `نص السؤال`, `(A)`–`(D)`, `الإجابة (حرف)`, `نص الإجابة`,
`الكلمات في الصندوق`, `إجابات مقبولة`). The reading sheet `فهم المقروء (Reading)` and the
dialogue sheet `المحادثات (Dialogues)` are joined by question code, so a passage arrives
with all its questions. Listening is not read from the Excel file: it lives in
`listening.js` with its audio.

## Where the data lives

Everything is stored in the browser (local storage), the same as the history platform:
the bank, the attempt history, the question statistics and a paper in progress. There is
no cloud project connected, so nothing leaves the device. The student accounts and the
release screen are built in and switch on when a Firebase project is added at the top of
the module script.

## The other platform

`Sultansoliman/sultan-history` is untouched by this repository. This is a separate
project with its own storage keys, so the two banks and the two histories never mix.
