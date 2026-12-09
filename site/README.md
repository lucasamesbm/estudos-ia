# Site

O site é gerado a partir dos arquivos Markdown do repositório. O conteúdo vive só nos `.md`: edite um README e o site muda junto.

## Ver localmente

```bash
python3 site/build.py
```

Depois abra `_site/index.html` no navegador.

## Publicar

A cada push na `main`, o GitHub Actions (`.github/workflows/site.yml`) gera o site e publica no GitHub Pages. Configuração única no GitHub: **Settings → Pages → Source: GitHub Actions**.

## Comandos

Aperte `/` em qualquer página para abrir a barra de comandos:

| Comando | O que faz |
| --- | --- |
| `/hoje` | Painel do dia |
| `/semana 3` (ou só `3`) | Abre a semana |
| `/proxima` | Vai para a próxima sessão |
| `/foco`, `/pausa`, `/parar` | Cronômetro de 50/10 min |
| `/checkin` | Copia o check-in da semana |
| `/md` | Copia o Markdown preenchido da semana |
| `/backup` | Copia o backup do progresso |
| `/projetos`, `/vagas`, `/recursos`... | Abre um guia |

## Passo a passo

Cada semana tem a seção `## Passo a passo diário`, com uma sessão por `###` (`### Ter 15/12 · 8h–11h30 · Tema`) e tarefas no formato `- [ ] \`tipo\` 40 min · texto`. O site lê esse formato: os tipos (`estudar`, `fazer`, `sozinho`, `saber`, `commit`) viram etiquetas coloridas e os minutos somam o tempo da sessão. Para mudar uma sessão, edite o Markdown.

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
