# Semana 05 — ML clássico II e Projeto 1

**Início:** 11/01/2027 · **Meta:** 25 h · **Bloco:** ML clássico (2 de 2)

**Objetivo:** dominar os modelos que mais ganham em dados tabulares e fechar o Projeto 1 com um pipeline limpo e reproduzível.

> **Semana mais pesada do bloco.** Prioridade: Projeto 1 > teoria > Kaggle. Se apertar, a competição do Kaggle vai para a semana 12 sem culpa.

## Tópicos

- [ ] Árvores de decisão: Gini e entropia; por que dão overfitting fácil (T2 · P2)
- [ ] Random Forest: bagging, muitas árvores em amostras diferentes votando (T2 · P2)
- [ ] Gradient boosting: cada árvore corrige a anterior; XGBoost e LightGBM (T2 · P2)
- [ ] Feature engineering: one-hot, target encoding, escala, features de data, nulos (T2 · P2)
- [ ] Pipelines: `Pipeline` + `ColumnTransformer` para evitar vazamento (T2 · P2)
- [ ] Hiperparâmetros: GridSearchCV, RandomizedSearchCV, noção de Optuna (T1 · P2)
- [ ] Interpretação: importância de features e SHAP (T1 · P1)
- [ ] Não supervisionado: K-means e PCA, só a ideia e um exemplo (T1 · P1)

## Onde estudar

- **Ver:** Andrew Ng, curso 2, semana 4 (árvores e ensembles).
- **Fazer:** Kaggle Learn, *Intermediate Machine Learning* e *Feature Engineering*.
- **Ler:** Géron, caps. 6 e 7 (árvores e ensembles) e as partes de PCA e K-means.
- **Ver:** StatQuest, *Decision Trees*, *Random Forests*, *Gradient Boost* (partes 1 e 2).
- **Consultar:** documentação do XGBoost, do LightGBM e do SHAP.
- **Extra:** competição iniciante do Kaggle (Titanic, Spaceship Titanic ou House Prices).

## Passo a passo diário

Cada sessão é uma lista para seguir de cima para baixo. Tipos de tarefa: `estudar` (ler ou assistir com anotações), `fazer` (exercício, pode consultar), `sozinho` (refazer sem consultar nada: é a prova de que aprendeu), `saber` (responder em voz alta, sem olhar) e `commit` (salvar no GitHub). Os minutos são uma estimativa: se estourar, siga a ordem de corte do `COMO-ESTUDAR.md`.

### Seg 11/01 · 19h–22h · Árvores e Random Forest
- [ ] `sozinho` 15 min · Autoteste da semana 4.
- [ ] `estudar` 60 min · StatQuest: *Decision Trees* (classificação), *Random Forests* parte 1.
- [ ] `estudar` 60 min · Andrew Ng, curso 2, semana 4 em 1,5x: árvores, entropia, ganho de informação, ensembles.
- [ ] `fazer` 30 min · Calcular no papel a impureza de Gini de um nó com 6 "sim" e 4 "não".
- [ ] `saber` 10 min · Por que a Random Forest erra menos que uma única árvore?
- [ ] `commit` · Diário.

### Ter 12/01 · 8h–11h30 · Ensembles e pipelines
- [ ] `estudar` 70 min · Géron caps. 6 e 7: árvores, bagging, Random Forest, boosting.
- [ ] `fazer` 90 min · Kaggle Learn Intermediate ML, lições 1 a 4: nulos, variáveis categóricas, pipelines, validação cruzada.
- [ ] `fazer` 40 min · Reescrever um exemplo com `ColumnTransformer`: numéricas (imputer + scaler) e categóricas (imputer + one-hot) num `Pipeline` só.
- [ ] `saber` 10 min · Por que dar `fit` no scaler só no treino? Como o `Pipeline` evita isso?
- [ ] `commit` · Notebook enviado.

### Ter 12/01 · 19h–21h30 · Projeto 1 em módulos
- [ ] `fazer` 30 min · Criar `src/data.py` (ler e separar), `src/features.py` (o `ColumnTransformer`) e `src/train.py`.
- [ ] `fazer` 90 min · Mover o código do notebook para esses módulos. Rodar `python -m src.train` do terminal até funcionar.
- [ ] `fazer` 20 min · Salvar resultados num `results.csv` (data, modelo, parâmetros, métrica).
- [ ] `commit` · Projeto 1 enviado.

### Qua 13/01 · 8h–11h30 · Gradient boosting
- [ ] `estudar` 60 min · StatQuest: *Gradient Boost* partes 1 e 2 (regressão e classificação).
- [ ] `fazer` 60 min · Kaggle Learn Intermediate ML, lições 5 a 7: XGBoost e vazamento de dados.
- [ ] `estudar` 30 min · Documentação do LightGBM ou XGBoost: parâmetros principais (`n_estimators`, `learning_rate`, `max_depth`/`num_leaves`).
- [ ] `fazer` 50 min · Comparar árvore, Random Forest e LightGBM num dataset do Kaggle Learn.
- [ ] `saber` 10 min · Diferença entre bagging e boosting.
- [ ] `commit` · Notebook enviado.

### Qua 13/01 · 19h–21h30 · Projeto 1: Random Forest e boosting
- [ ] `fazer` 90 min · Adicionar Random Forest e XGBoost/LightGBM ao pipeline do Projeto 1 com validação cruzada.
- [ ] `fazer` 30 min · Atualizar a tabela: baseline, modelos da semana 4, Random Forest, boosting.
- [ ] `fazer` 20 min · Uma feature nova (de data, razão entre colunas ou agrupamento) e o efeito dela na métrica.
- [ ] `commit` · Diário e Projeto 1.

### Qui 14/01 · 8h–11h30 · Tuning e interpretação
- [ ] `fazer` 60 min · `RandomizedSearchCV` no melhor modelo (ou Optuna, se quiser ir além). Anotar o ganho real em relação ao padrão.
- [ ] `estudar` 30 min · Documentação do SHAP: *An introduction to explainable AI with Shapley values* (até o primeiro exemplo com árvore).
- [ ] `fazer` 50 min · Importância de features (do modelo e por permutação) + `shap.summary_plot` e um gráfico de explicação de uma previsão.
- [ ] `estudar` 40 min · Géron: PCA e K-means, só as ideias. Rodar um exemplo de cada.
- [ ] `saber` 10 min · Como explicar a um gerente por que o modelo negou um crédito?
- [ ] `commit` · Projeto 1 enviado.

### Qui 14/01 · 19h–21h30 · Teste final e demo
- [ ] `fazer` 20 min · Treinar o melhor pipeline com todo o treino e avaliar **uma vez** no teste. Anotar no README.
- [ ] `fazer` 20 min · Salvar o pipeline inteiro com `joblib.dump`.
- [ ] `fazer` 70 min · `app.py` no Streamlit: formulário com as features principais → previsão.
- [ ] `fazer` 30 min · Publicar no Streamlit Community Cloud e testar o link em outro aparelho.
- [ ] `commit` · Projeto 1 com demo.

### Sex 15/01 · 8h–12h · README do Projeto 1 e fechamento
- [ ] `fazer` 90 min · README completo (modelo em `PROJETOS.md`): problema, dados, abordagem, tabela de resultados, importância de features, limitações, como rodar, link e GIF da demo.
- [ ] `sozinho` 30 min · Autoteste sem consultar.
- [ ] `fazer` 30 min · Retrospectiva, diário, check-in.
- [ ] `fazer` 60 min · Se sobrar: primeira submissão numa competição iniciante do Kaggle (Extra).
- [ ] `commit` · Projeto 1 pronto e markdown da semana enviado.

## Entrega da semana

- [ ] Projeto 1 pronto: pipeline em `src/`, tabela de modelos, importância de features, demo no Streamlit e README.

Pronta quando:
- [ ] `python -m src.train` (ou um comando equivalente) treina tudo do zero
- [ ] A tabela compara baseline, regressão e boosting, com média ± desvio
- [ ] O teste foi usado uma única vez, no fim, e o README diz isso
- [ ] A demo abre por um link público
- [ ] O README tem as seções: problema, dados, abordagem, resultados, limitações, como rodar

Link da entrega:

## Dicas que não estão no plano

- **Salve o pipeline inteiro** (`joblib.dump(pipeline)`) e não só o modelo. Assim a demo aplica exatamente o mesmo pré-processamento.
- **LightGBM e CatBoost lidam com categóricas sozinhos.** O CatBoost costuma ir muito bem em dados com muitas colunas categóricas, comuns em dados públicos brasileiros.
- **SHAP em uma frase para o gerente:** "o modelo partiu da média e cada característica empurrou a decisão para cima ou para baixo, nesta quantidade". Treine essa frase.
- **Tabela de experimentos simples já resolve:** um CSV com data, modelo, parâmetros, métrica e observação. O MLflow entra na semana 11 e vai ler essa mesma ideia.
- **Streamlit Community Cloud** publica direto de um repositório público do GitHub, de graça.

## Autoteste

Responda sem consultar nada. Se travar, volte ao tópico. No fim, copie as perguntas para o Anki.

**1. Por que a Random Forest erra menos que uma árvore?**

> Minha resposta:

**2. Bagging vs boosting?**

> Minha resposta:

**3. Por que dar fit no scaler só no treino?**

> Minha resposta:

**4. Como explicar a um gerente por que o crédito foi negado?**

> Minha resposta:

## Diário

| Dia | Horas | O que fiz | Onde travei |
| --- | --- | --- | --- |
| Seg | | | |
| Ter | | | |
| Qua | | | |
| Qui | | | |
| Sex | | | |
| **Total** | | | |

## Retrospectiva

- O que funcionou:
- O que mudo na próxima semana:

## Check-in

```text
Check-in semana 05
Horas: __ de 25
Entrega: feita / parcial / não feita — link:
Autoteste: __ de 4 sem consultar
Travei em:
Quero mudar:
```
