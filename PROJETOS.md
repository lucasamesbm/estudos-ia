# Projetos do portfólio

Três projetos completos, cada um em **repositório próprio**, com um problema real, métrica honesta, deploy e um README que explica as decisões. Isso vale mais que dez notebooks soltos.

| Projeto | Semanas | Mostra que você sabe | Stack |
| --- | --- | --- | --- |
| 1. ML clássico | 4 e 5 (+11) | Limpeza, feature engineering, comparação de modelos, interpretação | Pandas, scikit-learn, XGBoost/LightGBM, Streamlit |
| 2. Visão computacional | 7 e 8 (+11) | Dataset, transfer learning, mAP/F1, produção | PyTorch, Ultralytics ou torchvision, FastAPI, Docker, Gradio |
| 3. LLM com RAG e agente | 9 e 10 (+11) | Chunking, embeddings, busca vetorial, citação, avaliação, custo | API de LLM, Chroma ou pgvector, LangGraph, FastAPI |

## Todo projeto deve ter

- [ ] README com: problema, dados (fonte e licença), abordagem, resultados com números, limitações e como rodar
- [ ] Demo que funcione, por link (Hugging Face Spaces ou Streamlit Community Cloud), com GIF no topo do README
- [ ] Código em módulos (`src/`), não só notebook
- [ ] `requirements.txt` ou `pyproject.toml` com as versões fixadas
- [ ] Métrica honesta: baseline simples, conjunto de teste separado e casos em que o modelo erra
- [ ] Nenhum dado grande, peso de modelo ou chave de API no Git
- [ ] Licença do repositório (MIT é o padrão; atenção ao AGPL se usar Ultralytics, veja a semana 7)

## Projeto 1 — ML clássico com dados públicos brasileiros

**Escolher até:** quarta, 06/01 (semana 4).

Critérios de um bom dataset: pelo menos alguns milhares de linhas, uma coluna-alvo clara, colunas numéricas e categóricas misturadas, e um problema que você consiga explicar em uma frase.

| Ideia | Alvo | Onde achar |
| --- | --- | --- |
| Desempenho no ENEM | Nota (regressão) ou faixa de nota (classificação) a partir do questionário socioeconômico | Microdados do ENEM (INEP) ou Base dos Dados |
| Atraso de entrega no e-commerce | Pedido atrasou ou não | *Brazilian E-Commerce Public Dataset by Olist* (Kaggle) |
| Preço de imóveis | Preço do aluguel ou da venda | Datasets de anúncios no Kaggle (São Paulo, Porto Alegre etc.) |
| Evasão escolar ou universitária | Aluno evadiu ou não | Censo da Educação Superior (INEP) |
| Preço de combustíveis | Preço da semana seguinte (série temporal) | Série histórica de preços da ANP |
| Acidentes em rodovias federais | Gravidade do acidente | Dados abertos da PRF |

Recomendação: **ENEM** ou **Olist**. São bem conhecidos, têm muita discussão disponível e dão boas perguntas de negócio.

## Projeto 2 — Visão computacional servida por API

**Escolher até:** segunda, 25/01 (semana 7).

> **Regra fixa:** nenhum dado, peso ou código da empresa do estágio. Use um dataset público do mesmo *tipo* de problema e descreva a experiência do estágio no currículo.

| Ideia | Tipo | Onde achar |
| --- | --- | --- |
| Defeitos em superfícies metálicas | Detecção ou classificação | NEU Surface Defect Database; Roboflow Universe |
| Defeitos em placas de circuito (PCB) | Detecção | Roboflow Universe, "PCB defects" |
| EPI em canteiro de obra (capacete, colete) | Detecção | Roboflow Universe, "hard hat" / "PPE" |
| Doenças em folhas | Classificação | PlantVillage (Kaggle) |
| Anomalias industriais | Classificação / detecção de anomalia | MVTec AD (licença não comercial: ok para portfólio) |
| Contagem de objetos (veículos, pessoas) | Detecção + contagem | Roboflow Universe, COCO subset |

Recomendação: algo **industrial** (defeitos ou EPI). Conversa com a indústria de Santa Catarina e com o tipo de vaga de visão que aparece no Brasil, sem tocar no que a sua empresa faz.

## Projeto 3 — Assistente com RAG e agente

**Escolher até:** segunda, 08/02 (semana 9).

| Ideia | Documentos | Ferramentas do agente |
| --- | --- | --- |
| Assistente acadêmico | Regulamentos, calendário e editais públicos de universidades | Busca nos documentos, cálculo de prazo, calendário |
| Direitos do consumidor | Código de Defesa do Consumidor e orientações do Procon | Busca, calculadora de prazos de devolução |
| LGPD para pequenas empresas | Texto da LGPD e guias da ANPD | Busca, checklist de conformidade |
| Editais de fomento e bolsas | Editais públicos de CNPq, CAPES, FAPESC | Busca, filtro por prazo e área |

Recomendação: **assistente acadêmico** ou **editais**. Os documentos são públicos, as perguntas têm resposta verificável (bom para avaliar) e todo mundo entende o valor na hora.

## Modelo de README

```markdown
# Nome do projeto

Uma frase: o que faz e para quem.

**Demo:** link · ![gif da demo](docs/demo.gif)

## Problem
## Data
Fonte, licença, tamanho, como baixar.
## Approach
Principais decisões e por quê.
## Results
| Modelo | Métrica (média ± desvio) |
| --- | --- |
| Baseline | |
| ... | |
## Evaluation
Baseline, incerteza, análise de erros (semana 11).
## Limitations
## How to run
## Resumo em português
```

## Links

| Projeto | Repositório | Demo |
| --- | --- | --- |
| 1 | | |
| 2 | | |
| 3 | | |
