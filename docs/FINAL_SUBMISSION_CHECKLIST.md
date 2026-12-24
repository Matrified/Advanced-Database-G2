# Final Submission Checklist - CIT6234 Assignment 1 (G2 TT1L)

Deadline: **27 December 2026, 11:59 p.m.** (upload PDF to eBwise).
Report file: `report/final/G2_TT1L_Assignment 1_final.pdf` (rename to `G2_TT1L_Assignment 1.pdf`
for upload if eBwise asks for the group name).

Current build: 43 pages, one automatic table of contents, 21 tables, 35 figures.
28 screenshot boxes are still marked **SCREENSHOT STILL NEEDED**.

---

## A. Done in this pass (no action needed)

- [x] Monochrome academic report (Times New Roman 12 pt, 1.5 line spacing, justified, black
      headings, white tables with black borders, one TOC, landscape pages for the four big diagrams).
- [x] Student IDs filled on the cover, section 7.2 and Appendix A.
- [x] New editable draw.io diagrams: 3NF ERD, star schema, ETL workflow, RAG architecture
      (`diagrams/source/*.drawio`, exports PNG/SVG/PDF in `diagrams/exports/`).
- [x] Four reflection drafts (163-174 words each) in section 7.2.
- [x] Appendix C commit table generated from the real Git history.
- [x] `docs/SCREENSHOT_CAPTURE_GUIDE.md`, `docs/MANUAL_EVIDENCE_GUIDE.md`,
      `docs/REFLECTIONS_GUIDE.md`, `docs/GIT_EVIDENCE_GUIDE.md`.
- [x] Printable worksheets in `docs/worksheets/`.
- [x] `evidence/evidence_register_v2.csv` (full columns, filenames S01-S31).

## B. You must do before upload

### 1. Fix the evidence register lock (1 minute)

`evidence/evidence_register.csv` was open in another program during this pass, so the new
register was written to `evidence/evidence_register_v2.csv`.

- [ ] Close the program that has `evidence_register.csv` open (Excel/Notepad).
- [ ] Run `python scripts/docs/make_evidence_guides.py` (it overwrites `evidence_register.csv`),
      or delete the old file and rename `evidence_register_v2.csv` to `evidence_register.csv`.

### 2. Physical group evidence (do this together, real date)

- [ ] Print `docs/worksheets/S03_brainstorm_sketch_plan.pdf`, draw the sketch by hand with the
      group (follow `docs/MANUAL_EVIDENCE_GUIDE.md` section 1), photograph it, save as
      `evidence/selected/S02_task1_initial_brainstorm.png`.
- [ ] Print `docs/worksheets/S04_grain_worksheet_blank.pdf`, fill in the four answers by hand
      (section 2 of the guide), photograph it, save as `evidence/selected/S05_task2_grain_worksheet.png`.
- [ ] Print Appendix A of the report, all four members sign and date it by hand, photograph/scan
      it, save as `evidence/selected/S31_appendix_a_signed_statement.jpg`.
- [ ] Each member reads their draft in `docs/REFLECTIONS_GUIDE.md` and section 7.2, corrects any
      fact that is not true for them, and confirms it. Edit `scripts/report/content_2.py`
      (`REFLECTIONS` list) if text changes.
- [ ] Optional but good: add real meeting notes and photos to `docs/MEETING_LOG.md` and Appendix B.

### 3. Computer screenshots S01, S03, S04, S06-S30

- [ ] Follow `docs/SCREENSHOT_CAPTURE_GUIDE.md` item by item. Each item gives the exact command,
      expected output, filename and report figure. Save each PNG in `evidence/selected/`.
- [ ] Do not skip: S04 (holiday list), S11 (verification), S12-S18 (Task 4 outputs),
      S19-S21 and S23-S26 (EXPLAIN ANALYZE), S28-S30 (Task 6).

### 4. Rebuild the report and check

```bash
python -W ignore scripts/report/02_build_report.py
cp "report/final/G2_TT1L_Assignment 1_final.docx" "$LOCALAPPDATA/Temp/fcopy_final.docx"
powershell.exe -NoProfile -ExecutionPolicy Bypass -File scripts/report/02b_update_toc.ps1 -doc "$LOCALAPPDATA/Temp/fcopy_final.docx" -out "$LOCALAPPDATA/Temp/fcopy_final_out.docx"
powershell.exe -NoProfile -ExecutionPolicy Bypass -File scripts/report/export_pdf.ps1 -doc "$LOCALAPPDATA/Temp/fcopy_final_out.docx" -pdf "$LOCALAPPDATA/Temp/fcopy_plain.pdf"
cp "$LOCALAPPDATA/Temp/fcopy_final_out.docx" "report/final/G2_TT1L_Assignment 1_final.docx"
cp "$LOCALAPPDATA/Temp/fcopy_plain.pdf" "report/final/G2_TT1L_Assignment 1_final.pdf"
```

(Word must run on temp copies. Do not set updateFields in the docx; it hangs this template.)

- [ ] Open the final PDF. Search the text for `STILL NEEDED`: no result should remain.
- [ ] Check every inserted screenshot is readable and shows the correct application and output.
- [ ] Check the TOC page numbers match the content and the TOC appears only once.
- [ ] Check the cover has the four correct names and IDs.

### 5. GitHub

- [ ] Push the local repository to https://github.com/Matrified/Advanced-Database-G2 (if the push
      failed for you, open GitHub Desktop, add the project folder, publish to the existing
      `Matrified/Advanced-Database-G2` repository, do not create a new one).
- [ ] Each member accepts the collaborator invite and, from their own account, commits or reviews
      their real contribution (see `docs/GIT_EVIDENCE_GUIDE.md`).

### 6. Upload

- [ ] File name: `G2_TT1L_Assignment 1.pdf`
- [ ] Upload to eBwise before **27 Dec 2026, 11:59 p.m.**
- [ ] Keep the editable `.docx`, the diagrams folder and the signed paper copies.

---

## C. Rubric penalty check (from docs/RUBRIC_TRACKER.md)

- [ ] Hand-drawn brainstorming ERD photo inserted (S02)
- [ ] Handwritten grain worksheet photo inserted (S05)
- [ ] No query output shows `(0 rows)` without an explanation
- [ ] Data quality issue shown with all 4 parts (S08, S09, S10 + code + Table 8)
- [ ] Orphan check returns 0
- [ ] Screenshot for every Task 4 answer (S12-S18)
- [ ] EXPLAIN ANALYZE actual time for all 3 engines and all 4 optimisation stages (S19-S26)
- [ ] Before/after performance table filled with real ms
- [ ] Four different reflections, 150-200 words each
- [ ] Signed contribution statement from every member (S31)
