# Instructions for AI editors

This is Dhruv Pratap Singh's GitHub profile repository (`iamdpsingh/iamdpsingh`).
The owner's latest directive optimizes this profile for US/EU remote hiring in
Data Engineering, AI Engineering, and System Design roles.

- Keep `templates/profile.md` (and generated `README.md`) clean, concise,
  scannable in 10 seconds, and strictly structured into the 5 core sections:
  1) Header & Positioning, 2) Merged Open Source Contributions,
  3) Featured Production Systems (Pinned 6 table), 4) Remote Engineering Standards,
  5) Core Tech Stack & Contact.
- Do not reintroduce animated GIFs, snake grids, 35+ icon walls, high-school
  education, beginner certificates, or Arduino/IoT hardware projects.
- Edit `templates/profile.md` and run `python3 scripts/build_profile.py` rather
  than hand-editing `README.md` alone.
- Keep `docs/PROJECT_EVIDENCE.md` generated from `data/additional-projects.json`
  with all dates, evidence labels, caveats, and sources intact.
- Keep action pins and checkout-credential hardening in `.github/workflows/`.
- Run `python3 scripts/build_profile.py`, `python3 scripts/validate_profile.py`,
  `python3 -m unittest discover -s tests -v`, and `git diff --check` after edits.
