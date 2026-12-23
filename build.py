# build.py: turns every page in content/ into a web page in docs/
# Run with: python build.py
import shutil
from pathlib import Path
import markdown

template = Path("template.html").read_text(encoding="utf-8")

# Copy the style and images into docs/ (overwriting old copies)
# Note: if you delete a page from content/, also delete its .html file from docs/
shutil.copytree("assets", "docs/assets", dirs_exist_ok=True)
Path("docs/.nojekyll").touch()  # tells GitHub to serve the files as they are

# Convert each Markdown page and put it inside the template
for md_file in Path("content").glob("*.md"):
    text = md_file.read_text(encoding="utf-8")
    page = template.replace("{{ content }}", markdown.markdown(text))
    # Underline this page's link in the top bar (e.g. href="research.html">)
    link = f'href="{md_file.stem}.html">'
    page = page.replace(link, f'href="{md_file.stem}.html" aria-current="page">')
    Path("docs", md_file.stem + ".html").write_text(page, encoding="utf-8")
    print("Built", md_file.stem + ".html")
