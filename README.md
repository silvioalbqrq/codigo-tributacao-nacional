# Consulta Código de Tributação Nacional ↔ Atividade

Site estático (sem build, sem dependências): dado o **código de Tributação Nacional**,
mostra a atividade correspondente — e o contrário, da atividade ao código.

- Base: Anexo B — Lista de Serviços Nacional, SNNFSe v1.01 (22/01/2026) — 580 linhas, 338 códigos nacionais.
- Código nacional de 6 dígitos (ex.: `010101`, exibido como `01.01.01`).

## Como abrir localmente

Abra `index.html` no navegador, ou sirva a pasta:

```powershell
python -m http.server 8000
# http://localhost:8000
```

## Atualizar a base

```powershell
python gerar_dados.py "caminho\para\ANEXO_B-...md"
```

Isso regenera `dados.js` a partir da planilha oficial (UTF-8).

## Publicar no GitHub Pages

1. Crie um repositório e envie `index.html`, `dados.js`, `favicon.svg`, `favicon-32.png`, `apple-touch-icon.png`, `icon-192.png`, `icon-512.png`, `site.webmanifest`, `gerar_dados.py` e este `README.md`.
2. Em **Settings → Pages**, escolha a branch e a pasta raiz (`/`) e salve.
3. Acesse `https://<usuario>.github.io/<repositorio>/`.

## Arquivos

| Arquivo | Para quê |
|---|---|
| `index.html` | Página, estilos e busca (tudo inline, sem framework) |
| `dados.js` | Base gerada da planilha (`window.TRIBUTACAO`) |
| `gerar_dados.py` | Regenera `dados.js` |
| `favicon.svg` / `icon-*.png` / `apple-touch-icon.png` | Ícone do site (seta dupla ↔) nos tamanhos de favicon/PWA |
