"""Copy only the public site into a folder for GitHub Pages.

    python tools/stage_site.py _site

The research Markdown, build tools, workflows and README stay in the repository and are
not published. tools/check_library.py checks that no page links outside PUBLISHED.
"""
from pathlib import Path
import shutil, sys

ROOT = Path(__file__).resolve().parents[1]
PUBLISHED = ('index.html', 'origin.html', '404.html', 'styles.css', 'site.js', 'assets', 'library')


def main(dest):
    out = Path(dest).resolve()
    if out == ROOT or ROOT.is_relative_to(out) or out.exists():
        raise SystemExit(f'{out}: choose a new folder inside or outside the repository')
    out.mkdir(parents=True)
    for name in PUBLISHED:
        src = ROOT / name
        if src.is_dir():
            shutil.copytree(src, out / name)
        else:
            shutil.copy2(src, out / name)
    print(f'Staged {len(PUBLISHED)} site entries in {out}')


if __name__ == '__main__':
    if len(sys.argv) != 2:
        raise SystemExit('usage: python tools/stage_site.py OUTPUT_FOLDER')
    main(sys.argv[1])
