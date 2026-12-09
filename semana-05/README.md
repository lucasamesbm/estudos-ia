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

## Roteiro dia a dia

| Dia | Sessão | O que fazer | Feito |
| --- | --- | --- | --- |
| Seg 11/01 | 19h–22h | Revisar a semana 4. StatQuest árvores e Random Forest. Andrew Ng curso 2 semana 4 em 1,5x. | [ ] |
| Ter 12/01 | 8h–11h30 | Géron caps. 6 e 7. Kaggle Learn Intermediate ML, lições 1 a 4 (nulos, categóricas, pipelines). | [ ] |
| Ter 12/01 | 19h–21h30 | Projeto 1: montar o `Pipeline` + `ColumnTransformer` e mover o código do notebook para `src/` (`data.py`, `features.py`, `train.py`). | [ ] |
| Qua 13/01 | 8h–11h30 | StatQuest Gradient Boost + Kaggle Learn Intermediate ML, lições 5 a 7 (validação cruzada, XGBoost, vazamento). | [ ] |
| Qua 13/01 | 19h–21h30 | Projeto 1: Random Forest e XGBoost/LightGBM no pipeline. Tabela comparando com o baseline e os modelos da semana 4. | [ ] |
| Qui 14/01 | 8h–11h30 | Tuning com RandomizedSearchCV (ou Optuna). Importância de features + SHAP. Leitura rápida de PCA e K-means. | [ ] |
| Qui 14/01 | 19h–21h30 | Projeto 1: avaliar **uma vez** no teste. Demo no Streamlit (formulário → previsão). Publicar no Streamlit Community Cloud. | [ ] |
| Sex 15/01 | 8h–12h | README do Projeto 1 completo (modelo em `PROJETOS.md`). Autoteste e check-in. | [ ] |

Kaggle (3 submissões) e Kaggle Learn Feature Engineering: noites livres, fim de semana ou semana 12.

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
