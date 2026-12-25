# Content registry

One row per published or planned video. **Update this file in the same commit as every new video** (MASTER §11).
Before choosing a topic, search this table: a topic may repeat only with a clearly new angle (write the angle in the row).
Engine: v1 = `make_videoN.py` + `en/build.py` · v2 = `v2/studio.py` · v2.1 = `v21/engine.py`.

| # | Topic | Format | Engine | YouTube | Instagram |
|---|---|---|---|---|---|
| 1 | binary numbers | short 9:16 | v1 | published | published |
| 2 | UTF-8 bytes | short 9:16 | v1 | published | published |
| 3 | NULL | short 9:16 | v1 | published | published |
| 4 | COUNT | short 9:16 | v1 | published | published |
| 5 | index basics | short 9:16 | v1 | published | published |
| 6 | explain plan | short 9:16 | v1 | published | published |
| 7 | joins | short 9:16 | v1 | published | published |
| 8 | deadlock | short 9:16 | v1 | published | published |
| 9 | bind variables | short 9:16 | v1 | published | published |
| 10 | UNDO | short 9:16 | v1 | published | published |
| 11 | flashback | short 9:16 | v1 | published | published |
| 12 | partitioning | short 9:16 | v1 | published | published |
| 13 | parallel query | short 9:16 | v1 | published | published |
| 14 | materialized views | short 9:16 | v1 | published | published |
| 15 | optimizer statistics | short 9:16 | v1 | published | published |
| 16 | bind peeking | short 9:16 | v1 | published | published |
| 17 | SQL plan baselines | short 9:16 | v1 | published | published |
| 18 | redo & COMMIT | short 9:16 | v1 | published | published |
| 19 | result cache | short 9:16 | v1 | published | published |
| 20 | fragmentation & SHRINK | short 9:16 | v1 | published | published |
| 21 | AWR in 3 minutes | short 9:16 | v1 | published | published |
| 22 | UNDO vs REDO deep-dive | short 9:16 | v1 | published | published |
| 23 | datafiles vs log files | short 9:16 | v1 | published | published |
| 24 | latches & mutexes | short 9:16 | v1 | published | published |
| 25 | locks & enqueues | short 9:16 | v1 | published | published |
| 26 | shared pool & hard parse | short 9:16 | v1 | published | published |
| 27 | buffer cache | short 9:16 | v1 | published | published |
| 28 | indexes deep-dive | short 9:16 | v1 | published | published |
| 29 | reading execution plans | short 9:16 | v1 | published | published |
| 30 | SQL hints | short 9:16 | v1 | published | published |
| 31 | BULK COLLECT & FORALL | short 9:16 | v1 | published | published |
| 32 | PGA, sorts & TEMP | short 9:16 | v1 | published | published |
| 33 | analytic functions | short 9:16 | v1 | published | published |
| 34 | MERGE | short 9:16 | v1 | published | published |
| 35 | exception handling | short 9:16 | v1 | published | published |
| 36 | package state & ORA-04068 | short 9:16 | v1 | published | published |
| 37 | dynamic SQL & injection | short 9:16 | v1 | published | published |
| 38 | DBMS_SCHEDULER | short 9:16 | v1 | published | published |
| 39 | sequences & identity | short 9:16 | v1 | published | published |
| 40 | pagination | short 9:16 | v1 | published | published |
| 41 | mutating table | short 9:16 | v1 | published | published |
| 42 | collections | short 9:16 | v1 | published | published |
| 43 | temporary tables | short 9:16 | v1 | published | published |
| 44 | pipelined functions | short 9:16 | v1 | published | scheduled (Metricool, Nov 16-19) |
| 45 | isolation levels | short 9:16 | v1 | published | scheduled (Metricool, Nov 16-19) |
| 46 | FOR UPDATE SKIP LOCKED | short 9:16 | v1 | published | scheduled (Metricool, Nov 16-19) |
| 47 | DATE & TIMESTAMP traps | short 9:16 | v1 | published | scheduled (Metricool, Nov 16-19) |
| 48 | hierarchical queries | short 9:16 | v1 | published | scheduled (IG native, Nov 16-22) |
| 49 | constraints & unindexed FK | short 9:16 | v1 | published | scheduled (IG native, Nov 16-22) |
| 50 | PIVOT / UNPIVOT | short 9:16 | v1 | published | scheduled (IG native, Nov 16-22) |
| 51 | real order of SELECT | short 9:16 | v2 | published | scheduled (IG native, Nov 16-22) |
| 52 | GROUP BY & ORA-00979 | short 9:16 | v2 | published | scheduled (IG native, Nov 16-22) |
| 53 | JOIN from zero | short 9:16 | v2 | published | scheduled (IG native, Nov 16-22) |
| 54 | subqueries & NOT IN NULL trap | short 9:16 | v2 | published | scheduled (IG native, Nov 16-22) |
| 55 | COMMIT / ROLLBACK | short 9:16 | v2 | published | scheduled (IG native, Nov 16-22) |
| 56 | indexes from zero | short 9:16 | v2 | published | scheduled (IG native, Nov 16-22) |
| 57 | execution plans from zero (beginner angle; 6 & 29 were advanced) | short 9:16 | v2.1 | published (youtube.com/shorts/8ASy_q1y8k4) | scheduled (IG native, 2026-11-28 20:00) |
| long4 | NULL logic from zero (three-valued logic, IS NULL, NOT IN trap, NVL/COALESCE, aggregates, '' = NULL, NULLS FIRST/LAST) | long 16:9 | v2.1.1 | published (youtu.be/Cvnrs0rWjt0) | IG teaser scheduled 2026-12-08 20:00 |
| long5 | CASE from zero (simple vs searched, first TRUE wins, no ELSE, WHEN NULL, DECODE, ORA-00932, CASE in COUNT/SUM/ORDER BY, PL/SQL ORA-06592) | long 16:9 | v2.1.1 | published (youtu.be/0vHOnhGBwmA) | IG teaser scheduled 2026-12-09 20:00 |
| long6 | window functions from zero (OVER, PARTITION BY, ROW_NUMBER/RANK/DENSE_RANK, top-N per group + ORA-30483, order of execution, running totals, RANGE vs ROWS, LAG/LEAD) | long 16:9 | v2.1.2 | published (youtu.be/7NJNT5YBSgs; stuck first upload EuPHhM4cJUg deleted 2026-12-07 with owner OK) | IG teaser scheduled 2026-12-10 20:00 |
| long7 | LIKE from zero (% and _, four patterns, case sensitivity, phone-book analogy, INDEX RANGE SCAN vs TABLE ACCESS FULL, UPPER + function-based index, ESCAPE, ORA-01424, NULL, Oracle Text CONTAINS) | long 16:9 | v2.1.2 | published (youtu.be/QDhspOzewZ8) | IG teaser scheduled 2026-12-11 20:00 |
| long8 | INSERT / UPDATE / DELETE from zero (column lists, NULL/DEFAULT, INSERT…SELECT, ORA-00001/ORA-01400, UPDATE SET/WHERE, SELECT-first habit, DELETE vs TRUNCATE, COMMIT/ROLLBACK visibility, row locks, = NULL trap) | long 16:9 | v2.1.2 | published 2026-12-11 (youtu.be/jkCrMI9_Qe0) | IG teaser scheduled 2026-12-12 20:00 (Metricool) |
| long9 | Views from zero (saved SELECT, no rows stored, hide joins, hide columns + GRANT, DML through a simple view, ORA-01732, WITH CHECK OPTION / ORA-01402, WITH READ ONLY / ORA-42399, SELECT * expanded at creation, views are not faster → materialized view) | long 16:9 | v2.1.2 | published 2026-12-19 (youtu.be/AEcJ6DzCVP0) | IG teaser L9 scheduled 2026-12-19 20:00 (Metricool) |
| long10 | PL/SQL from zero: your first block (DECLARE/BEGIN/EXCEPTION/END, SET SERVEROUTPUT ON + /, variables, := vs =, ||, %TYPE, SELECT INTO, ORA-01403 / ORA-01422, EXCEPTION section and the WHEN OTHERS THEN NULL trap, IF/ELSIF/ELSE, FOR loop + cursor FOR loop, where blocks run) | long 16:9 | v2.1.2 | published 2026-12-26 (youtu.be/KpsNyX05YwA), playlist PL/SQL & Advanced SQL | no English IG teaser (IG is Azerbaijani-only now) |
| long11 | Cursors from zero (SELECT INTO vs many rows, work area + pointer, implicit cursor SQL%ROWCOUNT, DECLARE/OPEN/FETCH/CLOSE, %ROWTYPE, EXIT WHEN %NOTFOUND, last-row-twice bug, 4 attributes, ORA-06511/ORA-01001/ORA-01000, cursor FOR loop, parameters, BULK COLLECT LIMIT, 100-row prefetch) | long 16:9 | v2.1.2 | published 2026-12-26 (youtu.be/gwJnMcYEKAw), playlist PL/SQL & Advanced SQL | no English IG teaser (IG is Azerbaijani-only) |
| AZ1 | function on an indexed column: TRUNC(date) → date range (Azerbaijani; new angle vs long7 UPPER) | short 9:16, text-led | v2.1.2 | — | scheduled 2026-12-26 20:00 (Metricool) |
| AZ2 | JOIN fan-out doubles SUM → EXISTS ("find the bug" quiz) | short 9:16, Azerbaijani, text-led | v2.1.2 | — | scheduled 2026-12-27 20:00 (Metricool) |
| AZ3 | NOT IN + NULL returns 0 rows → NOT EXISTS (AZ version of 54) | short 9:16, Azerbaijani, text-led | v2.1.2 | — | scheduled 2026-12-28 20:00 (Metricool) |
| AZ4 | DELETE without WHERE → AS OF TIMESTAMP (AZ version of 11) | short 9:16, Azerbaijani, text-led | v2.1.2 | — | scheduled 2026-12-29 20:00 (Metricool) |
| AZ5 | BETWEEN loses the last day of the month (AZ version of 47) | short 9:16, Azerbaijani, text-led | v2.1.2 | — | scheduled 2026-12-30 20:00 (Metricool) |
| AZ6 | LEFT JOIN + WHERE acts as INNER JOIN | short 9:16, Azerbaijani, text-led | v2.1.2 | — | scheduled 2026-12-31 20:00 (Metricool) |
| AZ7 | ROWNUM before ORDER BY → FETCH FIRST (interview question, AZ version of 40) | short 9:16, Azerbaijani, text-led | v2.1.2 | — | scheduled 2027-01-01 20:00 (Metricool) |
| AZ8 | COUNT(*) vs COUNT(column): NULLs are not counted (A/B interview quiz) | short 9:16, Azerbaijani, text-led | v2.1.2 | — | scheduled 2027-01-02 20:00 (Metricool) |
| AZ9 | '' is NULL in Oracle → IS NULL | short 9:16, Azerbaijani, text-led | v2.1.2 | — | scheduled 2027-01-03 20:00 (Metricool) |
| AZ10 | ORA-01476 divide by zero → NULLIF(qty, 0) | short 9:16, Azerbaijani, text-led | v2.1.2 | — | scheduled 2027-01-04 20:00 (Metricool) |
| AZ11 | text column sorts '10' before '2' → TO_NUMBER / NUMBER column (countdown format) | short 9:16, Azerbaijani, text-led | v2.1.2 | — | scheduled 2027-01-05 20:00 (Metricool) |
| AZ12 | UNION drops duplicate rows → UNION ALL | short 9:16, Azerbaijani, text-led | v2.1.2 | — | scheduled 2027-01-06 20:00 (Metricool) |
| AZ13 | implicit conversion on a text column kills the index (+ ORA-01722 risk) → quote the literal | short 9:16, Azerbaijani, text-led | v2.1.2 | — | scheduled 2027-01-07 20:00 (Metricool) |
| AZ14 | ORA-01427 scalar subquery returns 2 rows → aggregate it | short 9:16, Azerbaijani, text-led | v2.1.2 | — | scheduled 2027-01-08 20:00 (Metricool) |
| AZ15 | ORA-00979 not a GROUP BY expression → column in GROUP BY or inside an aggregate | short 9:16, Azerbaijani, text-led | v2.1.2 | — | scheduled 2027-01-09 20:00 (Metricool) |
| AZ16 | AVG ignores NULL: 150 vs 100 → AVG(NVL(bonus,0)) (A/B quiz) | short 9:16, Azerbaijani, text-led | v2.1.2 | — | scheduled 2027-01-10 20:00 (Metricool) |
| AZ17 | TRUNCATE is DDL with an implicit COMMIT → ROLLBACK cannot help (story) | short 9:16, Azerbaijani, text-led | v2.1.2 | — | scheduled 2027-01-11 20:00 (Metricool) |
| AZ18 | aggregate in WHERE → ORA-00934 → HAVING (countdown) | short 9:16, Azerbaijani, text-led | v2.1.2 | — | scheduled 2027-01-12 20:00 (Metricool) |
| AZ19 | sequence gaps (rollback, cache) are normal; not for gapless numbers | short 9:16, Azerbaijani, text-led | v2.1.2 | — | scheduled 2027-01-13 20:00 (Metricool) |
| AZ20 | ORDER BY … DESC puts NULL first → NULLS LAST | short 9:16, Azerbaijani, text-led | v2.1.2 | — | scheduled 2027-01-14 20:00 (Metricool) |
| AZ21 | salary + NULL bonus = NULL → NVL (A/B quiz) | short 9:16, Azerbaijani, text-led | v2.1.2 | — | scheduled 2027-01-15 20:00 (Metricool) |
| long1 | Oracle query tuning guide | long 16:9 | v1 | published (youtu.be/4wCKJUGmJkI) | IG teaser L1 scheduled 2026-12-13 20:00 (Metricool) |
| long2 | row-by-row → set-based PL/SQL (52× faster) | long 16:9 | v1 | published (youtu.be/PsdrJkilqTY) | IG teaser L2 scheduled 2026-12-14 20:00 (Metricool) |
| long3 | how a SELECT runs (parse → optimize → execute → fetch) | long 16:9 | v2 | published (youtu.be/y4A-vURIPH4) | IG teaser L3 scheduled 2026-12-15 20:00 (Metricool) |

## Planned / ideas (not yet made)
| # | Topic | Angle |
|---|---|---|
| long4 | (choose) | 10–12 chapters, own 16:9 layout |
| ~~58~~ | NULL logic → made as long4 | done 2026-11-27 |
| ~~—~~ | CASE expressions → made as long5 | done 2026-11-28 |
| ~~long6~~ | window functions → made as long6 | done 2026-12-07 |
| ~~long7~~ | LIKE → made as long7 | done 2026-12-08 |
| ~~long8~~ | DML → made as long8 | done 2026-12-11 |
| ~~long9~~ | views → made as long9 | done 2026-12-19 |
| ~~long10~~ | PL/SQL block → made as long10 | done 2026-12-26 |
| ~~long11~~ | cursors → made as long11 | done 2026-12-26 |
| long12 | Exceptions from zero (predefined vs user-defined, RAISE, RAISE_APPLICATION_ERROR, SQLCODE/SQLERRM, propagation, WHEN OTHERS + RAISE, error logging) | beginner; announced at the end of long11 |
| — | procedures and functions, packages, triggers basics, sequences basics | beginner |

## Production log (v2.1+): one entry per video
| # | Date | Engine | Res/FPS | Duration | Render time | Peak RAM | TTS | QA | Files | Issues → fixes |
|---|---|---|---|---|---|---|---|---|---|---|
| demo | 2026-11-21 | v2.1 final | 1080×1920/30 | 17.1 s | 115 s (cold TTS) | 1148 MB | Kokoro sid16 0.9 | passed (A/B) | v21out/demo_new_final.mp4 | glow washed out highlighted row → halo glow; camera zoom hid title → zoom ≤1.08 |
| 57 | 2026-11-21 | v2.1.1 final | 1080×1920/30 | 173.9 s | 907 s video + 21 s audio (5216 frames, 0.35 s/frame/proc) | 1369 MB | Kokoro sid16 0.9 + OOV patch | all gates passed (−14.03 LUFS, −1.24 dBTP) | sql_video57_EN_execution_plans.mp4, covers/cover57.jpg, meta/cap5762.json | Kokoro silently SKIPPED words missing from lexicon-us-en (wants, columns, expects, optimizer, Oracle's…) → engine fix v2.1.1 `voice21.patch_lexicon` derives inflected forms; callout lines crossed table rows → pills under columns; camera pan pushed code under title → removed |
| long4 | 2026-11-27 | v2.1.1 final | 1920×1080/30 | 359.6 s | 1650 s video + 39 s audio | — | Kokoro sid16 0.9 + OOV patch + names in MANUAL | all gates passed (−14.03 LUFS, −1.24 dBTP) | long4_null_logic.mp4, thumbs/long4.jpg, meta/long4.json | Kokoro skipped example names (Sara, Rauf, Leyla) and 'subquery' → MANUAL entries; TTS cache key now includes MANUAL hash; table3d got ccol (NULL cells purple); blocklist patterns back./eod. narrowed to `back.\w` (plain English 'back.' was a false positive) |
| long5 | 2026-11-28 | v2.1.1 final | 1920×1080/30 | 323.6 s | 1488 s video + 33 s audio | — | Kokoro sid16 0.9 + OOV patch | all gates passed (−14.02 LUFS, −1.13 dBTP) | long5_case.mp4, thumbs/long5.jpg, meta/long5.json | `>=` in the YouTube description failed the no-< > gate → use ≥; single letters N/S/D/C read badly → {N|en}/{S|ess}/{D|dee}/{C|see}; added ELSE line inline instead of an overlay chip; easing name 'io' does not exist → in_out_cubic |
| long6 | 2026-12-07 | v2.1.2 final | 1920×1080/30 | 332.6 s | 1435 s video + 35 s audio | — | Kokoro sid16 0.9 + OOV patch | all gates passed after audio remaster (−14.06 LUFS, −1.76 dBTP) | long6_window_functions.mp4, thumbs/long6.jpg, meta/long6.json | first master hit TP +0.84 dBTP / 1 clipped sample (loudnorm fell back to dynamic) → v2.1.2: 4x-oversampled alimiter −2 dBFS after loudnorm in audio.master_2pass; audio remastered from mix.wav and remuxed (video stream copied); SQL static check flagged narration "doesn't … from … where" as SQL → script text changed to "does not" (the burned-in subtitle still says doesn't); name Nigar added to MANUAL |
| igteasers L4-L6 | 2026-12-07 | v2.1.2 final | 1080×1920/30 | 46–54 s | ~4–5 min each | — | Kokoro sid16 0.9 | all gates passed | igteaser_long4/5/6.mp4, covers/coverL4-6.jpg, meta/igteasers.json | 'is null' reads as 'his gnaw' → say 'the {IS NULL|is null} check'; table name labels collide with the title in portrait → tables at y≥370; IG: scheduled Dec 8/9/10 20:00 |
| long7 + igteaser L7 | 2026-12-08 | v2.1.2 final | 1920×1080/30 + 1080×1920/30 | 285.9 s + 67.8 s | ~24 min + ~5 min | — | Kokoro sid16 0.9 + OOV patch | all gates passed (−14.06 LUFS, −1.88 dBTP) | long7_like.mp4, igteaser_long7.mp4, thumbs/long7.jpg, covers/coverL7.jpg, meta/long7.json, meta/igteasers.json L7 | MANUAL += alina, natali, wildcard; digits in narration ('A_1') are skipped by Kokoro → write 'one'; emoji 🔍 renders as tofu → draw icons; a 2nd render started on top of a running one corrupts part*.mp4 → check `ps` first; YouTube: pressing Escape closed the upload dialog → reopened via 'Edit draft' (details kept); L6 teaser caption URL fixed to 7NJNT5YBSgs |
| long8 + igteaser L8 | 2026-12-11 | v2.1.2 final | 1920×1080/30 + 1080×1920/30 | 271.1 s + 66.9 s | ~20 min + ~5 min | — | Kokoro sid16 0.9 + OOV patch | long8: all gates passed except SQL static check = false positive (narration "it's all rows" apostrophe; same file with "it is" passes, 26 on-screen SQL blocks ok); teaser: all passed | long8_dml.mp4, igteaser_long8.mp4, thumbs/long8.jpg, covers/coverL8.jpg, meta/long8.json, meta/igteasers.json L8 | MANUAL += copied, vip; 'No WHERE means…' was heard as 'nowhere' → say 'without a WHERE'; avoid apostrophes in narration of scenes that also show SQL |
| igteasers L1-L3 (catch-up) | 2026-12-12 | v2.1.2 final | 1080×1920/30 | 69.3 s + 60.7 s + 62.2 s | ~5 min each | — | Kokoro sid16 0.9 + OOV patch | all gates passed | igteaser_long1-3.mp4, covers/coverL1-3.jpg, meta/igteasers.json L1-L3 | long1-3 predate the teaser rule, so IG had no post for them; scheduled via Metricool Dec 13/14/15 20:00. qa.py: `LIMIT n` is now allowed on a line with BULK COLLECT (valid PL/SQL). Confidentiality audit 2026-12-12: repos + full git history, all YouTube items (titles + descriptions) and all IG posts — 0 hits; private block list extended (terms live only in Claude memory / ~/.sqlvf_blocklist, never in git). |
| long9 + igteaser L9 | 2026-12-19 | v2.1.2 final | 1920×1080/30 + 1080×1920/30 | 287.8 s + 75.1 s | ~25 min + ~5 min | — | Kokoro sid16 0.9 + OOV patch | all gates passed (−14.06 LUFS, −1.86 dBTP, 19 SQL blocks ok) | long9_views.mp4, igteaser_long9.mp4, thumbs/long9.jpg, covers/coverL9.jpg, meta/long9.json, meta/igteasers.json L9 | ASR: sentence-initial 'A view' was heard as 'If you' → start with 'The view' / 'So views'; 'id' read as a word → {id\|I D}. Facts checked in Oracle docs: ORA-01402, ORA-42399, ORA-01732, SELECT * expanded at view creation. |
| long10 | 2026-12-26 | v2.1.2 final | 1920×1080/30 | 270.7 s | ~23 min | — | Kokoro sid16 0.9 + OOV patch | all gates passed (−14.07 LUFS, −1.91 dBTP, 13 SQL blocks ok) | long10_plsql_block.mp4, thumbs/long10.jpg, meta/long10.json | MANUAL += overdrawn, var; VARCHAR2 → {VARCHAR2\|var char two}; scene alpha before its beat must be 0 (`g.on(k,.2) if g.b>=k else 0`); ASR flags only name quirks (Rauf→Ralph) |
| AZ8–AZ14 | 2026-12-26 | v2.1.2 final | 1080×1920/30 | 20.9–28.6 s | ~1.5 min each | — | silent (ReadingProvider) | all gates passed | az8…az14_*.mp4, covers/coverAZ8-14.jpg, meta/az.json | `v21/az_set2.py` (+countdown, errbox helpers); a literal `COUNT(*)` in narration loses the `*` (emphasis markup) → say it in words; sfx beat index must exist (AZ13 needed a 2nd line); make_cover has no ORANGE → YEL |
| long11 | 2026-12-26 | v2.1.2 final | 1920×1080/30 | 296.0 s | 977 s video + 21 s audio | — | Kokoro sid16 0.9 + OOV patch | all gates passed (−14.05 LUFS, −1.77 dBTP, 17 SQL blocks ok) | long11_cursors.mp4, thumbs/long11.jpg, meta/long11.json | first title was 101 chars → YouTube max 100; sentence-initial 'A cursor' heard as 'Ecursor' → 'Cursors can…'; unrevealed cards drawn with alpha 0 still paint a dark patch → `if al <= 0: continue`; `g.only(k, k2, delay)` — the 2nd arg is the END beat, not a delay; `pointer()` helper + `sql_exec(run=)` line cursor for fetch animations |
| AZ15–AZ21 | 2026-12-26 | v2.1.2 final | 1080×1920/30 | 26.1–32.3 s | ~2 min each | — | silent (ReadingProvider) | all gates passed | az15…az21_*.mp4, covers/coverAZ15-21.jpg, meta/az.json | `v21/az_set3.py`; narration lines must not start with an UPPERCASE SQL word (static check) → start with Çünki/Deməli/Həll; chip(tcol=) needs a colour, not None |
