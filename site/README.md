# Site

O site é gerado a partir dos arquivos Markdown do repositório. O conteúdo vive só nos `.md`: edite um README e o site muda junto.

## Ver localmente

```bash
python3 site/build.py
```

Depois abra `_site/index.html` no navegador.

## Publicar

A cada push na `main`, o GitHub Actions (`.github/workflows/site.yml`) gera o site e publica no GitHub Pages. Configuração única no GitHub: **Settings → Pages → Source: GitHub Actions**.

## Como o progresso funciona

- Checkboxes, respostas do autoteste, diário, link da entrega e retrospectiva ficam salvos no navegador (localStorage).
- O que está marcado no Markdown (`[x]`, respostas, horas) aparece como valor inicial no site.
- Na sexta, use **Copiar Markdown preenchido** na página da semana, cole no `semana-XX/README.md` e faça o commit. Assim o progresso fica no repositório e vale em qualquer aparelho.
- **Copiar backup** (na página Hoje) leva todo o progresso para outro navegador.

## Arquivos

| Arquivo | Para quê |
| --- | --- |
| `build.py` | Lê os `.md` e monta `_site/index.html` |
| `template.html` | Layout, estilo e toda a interatividade |
| `vendor/marked.min.js` | Conversor de Markdown (marked 12.0.2, licença MIT) |
