# Junnan Liu

Personal academic homepage: https://jnanliu.github.io/

Built with the original [Minimal Light](https://github.com/yaoyao-liu/minimal-light) layout, with locally hosted Inter for reading and Maple Mono for BibTeX. The site includes publication figures and a downloadable CV.

## Update the homepage

- Edit `template.html` for biography, experience, education, and social links.
- Education is hidden. To restore it, set `SHOW_EDUCATION = True` in `build.py` and rebuild.
- Edit `data/publications.json` for selected publications.
- Add citation files to `assets/bibtex/` and figures to `assets/img/papers/`.
- Update typography and layout in `assets/css/font.css`, `assets/css/presentation.css`, and `assets/css/affiliations.css`.
- Run `python3 build.py` to regenerate `index.html`, then commit the changes.

## Preview

Run `python3 -m http.server 8765 --bind 127.0.0.1` and open http://127.0.0.1:8765/. No Node or Jekyll installation is required.

## Deployment

GitHub Pages serves the root of the `main` branch. The `.nojekyll` file keeps the generated HTML and assets unchanged.

## Credits

- Minimal Light template: `LICENSE-template`.
- [Inter](https://rsms.me/inter/) by Rasmus Andersson (via Google Fonts). See `assets/fonts/inter/OFL.txt` and `assets/fonts/inter/SOURCE.txt`.
- Maple Mono v7.9: `assets/fonts/maple-mono/LICENSE.txt` and `SOURCE.txt`.
- Organization logos and paper figures belong to their respective authors and institutions.
