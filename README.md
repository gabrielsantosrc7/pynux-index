# Índice PyNux

Biblioteca de pacotes curada do PyNux IDE (modelo Pydroid, não Termux).

- `catalog.json` — catálogo que o app lê (nome, descrição, embutido ou instalável).
- `simple/` — índice PEP 503 gerado por `tools/build_index.py`.
- `wheels/<pacote>/` — wheels testados (Python 3.10, arm64) servidos pelo índice.

Hospedagem alvo: GitHub Pages deste repositório. Se o índice cair, o app
usa o catálogo embutido e o instalador cai para PyPI/Chaquopy — o app
nunca depende do índice para abrir ou rodar o que já está instalado.
