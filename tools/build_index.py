#!/usr/bin/env python3
"""Gera as páginas PEP 503 (simple/) a partir de catalog.json + wheels/.

Uso: coloque arquivos .whl em wheels/<pacote>/ e rode este script.
Cada link leva #sha256=<hash> para o cliente conferir integridade.
"""
import hashlib, html, json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
catalog = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
simple = ROOT / "simple"
simple.mkdir(exist_ok=True)

names = []
for pkg in catalog["packages"]:
    name = pkg["name"].lower().replace("_", "-")
    names.append(name)
    page_dir = simple / name
    page_dir.mkdir(parents=True, exist_ok=True)
    links = []
    wheel_dir = ROOT / "wheels" / name
    if wheel_dir.is_dir():
        for wheel in sorted(wheel_dir.glob("*.whl")):
            digest = hashlib.sha256(wheel.read_bytes()).hexdigest()
            links.append(f'<a href="../../wheels/{name}/{wheel.name}#sha256={digest}">{html.escape(wheel.name)}</a><br/>')
    (page_dir / "index.html").write_text(
        "<!DOCTYPE html><html><body>\n" + "\n".join(links) + "\n</body></html>\n",
        encoding="utf-8",
    )

(simple / "index.html").write_text(
    "<!DOCTYPE html><html><body>\n"
    + "\n".join(f'<a href="{n}/">{n}</a><br/>' for n in names)
    + "\n</body></html>\n",
    encoding="utf-8",
)
print(f"índice gerado: {len(names)} pacotes em {simple}")
