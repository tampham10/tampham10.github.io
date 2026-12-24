# Tâm Phạm · portfolio website

Static bilingual (English / Vietnamese) site. No framework, no build tools beyond Python 3.

- Edit text in `src/content.py` (every text is an `(English, Vietnamese)` pair), then run `python3 src/build.py`.
- `TODO(...)` texts show as yellow highlights: fill them before going live.
- Photo: put it in `assets/img/` and set `SITE["photo"]` in `src/content.py`.
- Project images: add `"thumb"`, `"cover"` and image paths in `"gallery"` for each project.
- Language: English by default; the button in the menu switches, and `?lang=vi` opens Vietnamese.
- Hosting: GitHub Pages serves the folder as is (index.html at the root).

## MoMo edition

Copy of the main site for the MoMo public-services application. Changes are in `src/momo.py`; `src/content.py` holds the shared base. Hosted at https://tampham10.github.io/momo/ (folder `momo/` of the main site repository).
