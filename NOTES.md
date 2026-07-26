# Repository notes

- The canonical submission is `paper/submission.pdf` (7 pages). `SUBMISSION.md` is the
  markdown source of the same content; `README.md` is the landing page.
- `confirm_A/` holds the confirmation experiment: `confirm_raw.json` (288 frozen samples
  with seeds and settings), `confirm.py` (generation), `analyse.py` (analysis). Running
  `python3 confirm_A/analyse.py` reproduces every headline number with no credentials.
- `discovery_A_FROZEN_20260726T172729Z/` is the write-protected discovery record.
- `calibration_v2/` is the blind cross-vendor calibration on the AuditBench Russia proxy.
- `out/`, `freeze.json`, and `data/corpus.txt` are the earlier white-box calibration (v1)
  that FAILED to recover the principal. They are retained as an honest negative record and
  are not part of the reported method, which is behavioural (see the PDF).
