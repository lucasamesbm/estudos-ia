# Semana 00 — Preparação

**Quando:** 09/12 a 13/12/2026 · **Meta:** 3 a 5 h, sem pressa

**Objetivo:** chegar na segunda, 14/12, com tudo instalado e sem nenhuma decisão pendente. A semana 1 começa direto no conteúdo.

## Checklist

### Contas
- [ ] GitHub: conta com foto, nome e bio ("Estudante de IA • Visão Computacional • LLMs")
- [ ] **GitHub Student Developer Pack** (education.github.com/pack), com o e-mail da UniSATC. É grátis e dá Copilot, créditos em nuvem e domínio. A aprovação pode levar alguns dias, então peça já.
- [ ] Kaggle: conta criada e **telefone verificado** (sem isso não libera a GPU gratuita, que você vai usar nas semanas 6 e 7)
- [ ] Google Colab: testar que abre e roda um notebook
- [ ] Hugging Face: conta criada (Spaces e modelos nas semanas 8 a 10)
- [ ] Coursera: conta criada (Andrew Ng na semana 4, em modo ouvinte)

### Máquina
- [ ] Python 3.11 ou 3.12 instalado (evite a versão mais nova: algumas bibliotecas de ML demoram a dar suporte)
- [ ] **uv** instalado (gerenciador de ambientes e pacotes, bem mais rápido que pip + venv)
- [ ] VS Code com as extensões Python, Jupyter e Ruff
- [ ] Git configurado: `git config --global user.name` e `user.email` (o mesmo e-mail do GitHub, para os commits contarem no perfil)
- [ ] Chave SSH adicionada ao GitHub, ou login pelo GitHub CLI (`gh auth login`)

### Repositório
- [ ] Repositório `estudos-ia` criado no GitHub e clonado na máquina
- [ ] Ambiente criado e testado:

```bash
uv venv
```

```bash
uv pip install -r requirements.txt
```

```bash
uv run jupyter lab
```

- [ ] Primeiro commit e push feitos

### Decisões antecipadas
- [ ] Separar 2 ou 3 datasets candidatos para a EDA da semana 1 (veja `RECURSOS.md`, seção Dados)
- [ ] Ler `PROJETOS.md` e anotar ideias para os 3 projetos (ainda não precisa decidir)
- [ ] Combinar com quem mora com você os horários de estudo (manhãs de terça a quinta)
- [ ] Criar um baralho no Anki chamado "IA" (as perguntas do autoteste vão para lá toda sexta)

## Teste rápido do ambiente

Num notebook, rode:

```python
import numpy as np, pandas as pd, matplotlib, seaborn, sklearn
print(np.__version__, pd.__version__, sklearn.__version__)
```

Se imprimir as três versões sem erro, a semana 0 está fechada.
