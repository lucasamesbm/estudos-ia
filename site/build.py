"""Gera o site a partir dos arquivos Markdown do repositório.

Uso, na raiz do repositório:

    python3 site/build.py

Saída: _site/index.html (um arquivo só, sem dependências externas além das fontes).
"""

import json
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
OUT = ROOT / "_site"

PAGES = [(f"semana-{n:02d}", f"semana-{n:02d}/README.md") for n in range(13)] + [
    ("como-estudar", "COMO-ESTUDAR.md"),
    ("checkin", "CHECKIN.md"),
    ("projetos", "PROJETOS.md"),
    ("recursos", "RECURSOS.md"),
    ("vagas", "VAGAS.md"),
    ("fase-2", "FASE-2.md"),
    ("sobre", "README.md"),
]


def main() -> None:
    pages = []
    for pid, rel in PAGES:
        path = ROOT / rel
        if not path.exists():
            print(f"aviso: {rel} não encontrado, pulando")
            continue
        md = path.read_text(encoding="utf-8")
        title = next((l[2:].strip() for l in md.splitlines() if l.startswith("# ")), pid)
        pages.append({"id": pid, "file": rel, "title": title, "md": md})

    data = json.dumps({"pages": pages, "built": date.today().isoformat()}, ensure_ascii=False)
    data = data.replace("</", "<\\/")
    marked = (SITE / "vendor" / "marked.min.js").read_text(encoding="utf-8")

    html = (SITE / "template.html").read_text(encoding="utf-8")
    html = html.replace("/*__DATA__*/", data).replace("/*__MARKED__*/", marked)

    OUT.mkdir(exist_ok=True)
    (OUT / "index.html").write_text(html, encoding="utf-8")
    print(f"ok: {len(pages)} páginas → {OUT / 'index.html'} ({len(html) // 1024} KB)")


if __name__ == "__main__":
    main()
