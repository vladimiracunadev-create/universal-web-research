"""Genera un PDF por documento y uno consolidado a partir de los Markdown.

Uso, desde la raíz del repositorio:
    uv run --no-project --with markdown python docs/system-documentation/assets/build_pdf.py

Necesita Chrome o Edge. Los diagramas Mermaid requieren ``mmdc``; sin él quedan como código.
"""

import argparse
import base64
import hashlib
import html
import re
import shutil
import subprocess
import sys
import tempfile
import tomllib
from datetime import date
from pathlib import Path

import markdown

DOCS = Path(__file__).resolve().parent.parent
ROOT = DOCS.parent.parent
CACHE = Path(tempfile.gettempdir()) / "uwr-docs-pdf"
BROWSERS = [
    "chrome",
    "chromium",
    "msedge",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
]
CSS = """
@page { size: A4; margin: 18mm 15mm;
  @bottom-center { content: counter(page) " / " counter(pages); font-size: 8pt; } }
body { font: 10pt/1.45 "Segoe UI", system-ui, sans-serif; color: #111; margin: 0; }
.cover { height: 220mm; display: flex; flex-direction: column; justify-content: center; }
.doc { break-before: page; }
h1 { font-size: 18pt; } h2 { font-size: 13pt; break-after: avoid; }
table { border-collapse: collapse; width: 100%; font-size: 8.5pt; margin: 8px 0; }
th, td { border: 1px solid #999; padding: 3px 5px; text-align: left; vertical-align: top; }
td code { overflow-wrap: anywhere; }
th { background: #e8eef5; }
tr { break-inside: avoid; }
code { font-family: Consolas, monospace; font-size: 0.92em; }
pre { background: #f3f4f6; padding: 8px; white-space: pre-wrap; break-inside: avoid; }
img { display: block; margin: 8px auto; max-width: 100%; max-height: 220mm; object-fit: contain; }
.warn { color: #a00; }
"""


class Diagrams:
    def __init__(self) -> None:
        self.mmdc = shutil.which("mmdc")
        self.done: set[str] = set()
        self.failed: set[str] = set()

    def render(self, source: str) -> str:
        key = hashlib.sha256(source.encode()).hexdigest()[:16]
        target = CACHE / f"{key}.png"
        if not target.exists() and self.mmdc:
            code = CACHE / f"{key}.mmd"
            code.write_text(source, encoding="utf-8", newline="\n")
            subprocess.run(
                [self.mmdc, "-i", str(code), "-o", str(target), "-s", "2", "-b", "white"],
                check=False,
                capture_output=True,
            )
        if not target.exists():
            self.failed.add(key)
            return (
                '<p class="warn">Diagrama sin renderizar; se muestra su código.</p>'
                f"<pre>{html.escape(source)}</pre>"
            )
        self.done.add(key)
        png = target.read_bytes()
        # La mitad del ancho real (se rasteriza a escala 2); el CSS lo acota a la página.
        width = int.from_bytes(png[16:20], "big") // 2
        data = base64.b64encode(png).decode()
        return f'<img style="width:{width}px" src="data:image/png;base64,{data}">'


def convert(path: Path, diagrams: Diagrams) -> str:
    text = path.read_text(encoding="utf-8")
    blocks: list[str] = []

    def stash(match: re.Match[str]) -> str:
        blocks.append(diagrams.render(match.group(1)))
        return f"\n\nDIAGRAMA{len(blocks) - 1}FIN\n\n"

    text = re.sub(r"```mermaid\n(.*?)```", stash, text, flags=re.DOTALL)
    body = markdown.markdown(text, extensions=["tables", "fenced_code", "toc"])
    for number, block in enumerate(blocks):
        body = body.replace(f"<p>DIAGRAMA{number}FIN</p>", block)
    # Los enlaces entre documentos apuntan al PDF hermano.
    body = re.sub(r'href="(\d\d-[\w-]+)\.md(#[^"]*)?"', r'href="\1.pdf"', body)
    return body.replace('href="pdf/', 'href="')


def page(title: str, meta: str, bodies: list[str]) -> str:
    cover = (
        f'<div class="cover"><h1>Universal Web Research</h1><h2>{html.escape(title)}</h2>'
        f"<p>{meta}</p></div>"
    )
    content = "".join(f'<div class="doc">{body}</div>' for body in bodies)
    return (
        f'<!doctype html><html lang="es"><meta charset="utf-8"><title>{html.escape(title)}</title>'
        f"<style>{CSS}</style><body>{cover}{content}</body></html>"
    )


def print_pdf(browser: str, source: str, target: Path) -> None:
    page_file = CACHE / f"{target.stem}.html"
    page_file.write_text(source, encoding="utf-8", newline="\n")
    target.unlink(missing_ok=True)
    subprocess.run(
        [
            browser,
            "--headless=new",
            "--disable-gpu",
            f"--user-data-dir={CACHE / 'profile'}",
            "--no-pdf-header-footer",
            f"--print-to-pdf={target}",
            page_file.as_uri(),
        ],
        check=True,
        capture_output=True,
        timeout=180,
    )
    if not target.exists() or target.stat().st_size == 0:
        sys.exit(f"No se generó {target.name}")


def contents(body_files: list[Path]) -> str:
    items = "".join(
        f"<li>{html.escape(path.read_text(encoding='utf-8').splitlines()[0].lstrip('# '))}</li>"
        for path in body_files
    )
    return f"<h1>Índice</h1><ul>{items}</ul>"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--only", help="nombre de un solo .md")
    args = parser.parse_args()

    browser = next((found for name in BROWSERS if (found := shutil.which(name))), None)
    if not browser:
        sys.exit("No hay Chrome ni Edge: no se generaron los PDF.")
    CACHE.mkdir(exist_ok=True)
    out = DOCS / "pdf"
    out.mkdir(exist_ok=True)

    project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"]
    commit = subprocess.run(
        ["git", "rev-parse", "--short", "HEAD"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=True,
    ).stdout.strip()
    meta = f"Versión {project['version']} · commit {commit} · {date.today():%d-%m-%Y}"

    files = [DOCS / "README.md", *sorted(DOCS.glob("[0-9][0-9]-*.md"))]
    if args.only:
        files = [path for path in files if path.name == args.only]
    diagrams = Diagrams()
    bodies = []
    for path in files:
        body = convert(path, diagrams)
        bodies.append(body)
        title = path.read_text(encoding="utf-8").splitlines()[0].lstrip("# ")
        print_pdf(browser, page(title, meta, [body]), out / f"{path.stem}.pdf")
    if not args.only:
        print_pdf(
            browser,
            page("Documentación de sistema completa", meta, [contents(files), *bodies]),
            out / "universal-web-research-completo.pdf",
        )
    print(
        f"PDF: {len(bodies)} documentos. Diagramas: {len(diagrams.done)} renderizados, "
        f"{len(diagrams.failed)} como código."
    )


if __name__ == "__main__":
    main()
