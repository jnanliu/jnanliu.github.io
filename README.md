# Junnan Liu

Personal academic homepage: https://jnanliu.github.io/

Built with the original [Minimal Light](https://github.com/yaoyao-liu/minimal-light) layout, with local Maple Mono fonts, publication figures, and a downloadable CV.

## Update the homepage

- Edit `template.html` for biography, experience, education, and social links.
- Edit `data/publications.json` for selected publications.
- Add citation files to `assets/bibtex/` and figures to `assets/img/papers/`.
- Update typography and layout in `assets/css/presentation.css` and `assets/css/affiliations.css`.
- Run `python3 build.py` to regenerate `index.html`, then commit the changes.

## Preview

Run `python3 -m http.server 8765 --bind 127.0.0.1` and open http://127.0.0.1:8765/. No Node or Jekyll installation is required.

## Deployment

GitHub Pages serves the root of the `main` branch. The `.nojekyll` file keeps the generated HTML and assets unchanged.

## Credits

- Minimal Light template: `LICENSE-template`.
- Maple Mono v7.9: `assets/fonts/maple-mono/LICENSE.txt` and `SOURCE.txt`.
- Organization logos and paper figures belong to their respective authors and institutions.
