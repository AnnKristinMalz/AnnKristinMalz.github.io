# Ann-Kristin Malz

Personal academic website: https://annkristinmalz.github.io

## How to update

1. Edit the pages in `content/` (Markdown) or the design in `assets/style.css`.
2. Run `python build.py` (first time only: `pip install markdown`).
3. Open `docs/index.html` in a browser to check it.
4. Commit and push. GitHub publishes the `docs/` folder.

## Files

- `content/`: one Markdown file per page (`index.md` = Home, `research.md`, `publications.md`, `cv.md`)
- `assets/`: style, images and the light/dark mode script
- `template.html`: shared page structure: the top bar with page links, and the fact box (photo, details, links) shown on every page
- `build.py`: turns `content/` into web pages in `docs/`
- `docs/`: the generated website. Don't edit it, it's overwritten every time. If you delete a page from `content/`, also delete its `.html` file here.

## Adding a page

1. Create `content/newpage.md`.
2. Add a link to it in the top bar in `template.html`.
3. Run `python build.py`.
