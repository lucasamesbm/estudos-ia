# Semana 04 — ML clássico I

**Início:** 04/01/2027 · **Meta:** 25 h · **Bloco:** ML clássico (1 de 2)

**Objetivo:** treinar e avaliar corretamente modelos de regressão e classificação, escolhendo a métrica certa para cada problema.

## Tópicos

- [ ] Tipos de aprendizado: supervisionado ou não, regressão ou classificação, com exemplo real de cada (T2 · P—)
- [ ] Treino, validação e teste: o teste só no final; `train_test_split` com `stratify` (T2 · P2)
- [ ] Regressão linear e logística: logística = reta passada pela sigmoide, sai uma probabilidade (T3 · P2)
- [ ] KNN: vizinhos mais próximos; por que escalar as features (T2 · P2)
- [ ] Métricas de regressão: MAE, RMSE, R²; quando o MAE é mais honesto (T2 · P2)
- [ ] Métricas de classificação: matriz de confusão, precisão, recall, F1, ROC-AUC; acurácia engana com desbalanceamento (T3 · P2)
- [ ] Overfitting e regularização: viés vs variância, curvas de aprendizado, L1 e L2 (T2 · P2)
- [ ] Validação cruzada: `cross_val_score`, `KFold`; um único split pode mentir (T2 · P2)

## Onde estudar

- **Ver e fazer:** *Machine Learning Specialization* (Andrew Ng, Coursera, modo ouvinte), curso 1. Assista em 1,5x e faça os labs opcionais. Não precisa ver tudo: priorize regressão logística, custo, regularização e overfitting.
- **Ler e fazer:** *Mãos à Obra* (Géron), caps. 2, 3 e 4. O cap. 2 é o melhor modelo de projeto completo que existe.
- **Ver:** StatQuest: regressão logística, matriz de confusão, ROC e AUC, viés e variância.
- **Consultar:** guia do usuário do scikit-learn, seções *Supervised learning* e *Model evaluation*.

## Roteiro dia a dia

| Dia | Sessão | O que fazer | Feito |
| --- | --- | --- | --- |
| Seg 04/01 | 19h–22h | Revisar as semanas 2 e 3 (autotestes). Andrew Ng curso 1, semana 1 em 1,5x. Ler este roteiro e o `PROJETOS.md`. | [ ] |
| Ter 05/01 | 8h–11h30 | Géron cap. 2, primeira metade (obter dados, explorar, preparar), digitando o código. | [ ] |
| Ter 05/01 | 19h–21h30 | Géron cap. 2, segunda metade (treinar, validação cruzada, ajuste fino, avaliar no teste). | [ ] |
| Qua 06/01 | 8h–11h30 | Géron cap. 3 (classificação, métricas, matriz de confusão, ROC). StatQuest de ROC e AUC. | [ ] |
| Qua 06/01 | 19h–21h30 | Regressão logística do zero, reaproveitando o gradiente descendente da semana 3. Comparar com o scikit-learn. **Escolher o dataset do Projeto 1.** | [ ] |
| Qui 07/01 | 8h–11h30 | Géron cap. 4 (regularização, curvas de aprendizado) + Andrew Ng semana 3 (overfitting). StatQuest viés e variância. | [ ] |
| Qui 07/01 | 19h–21h30 | Projeto 1: criar o repositório, baixar os dados, EDA rápida, definir a métrica e o baseline. | [ ] |
| Sex 08/01 | 8h–12h | Projeto 1: baseline + 2 modelos com validação cruzada, numa tabela. README inicial. Autoteste e check-in. | [ ] |

## Entrega da semana

- [ ] Dataset do Projeto 1 escolhido, baseline + 2 modelos avaliados com validação cruzada.

Pronta quando:
- [ ] O repositório do Projeto 1 existe, com README dizendo o problema, a métrica escolhida e **por que** essa métrica
- [ ] O conjunto de teste foi separado no primeiro dia e ainda não foi usado
- [ ] A tabela mostra média ± desvio padrão entre os folds para o baseline e os 2 modelos

Link da entrega:

## Dicas que não estão no plano

- **Escolha a métrica antes de treinar qualquer coisa** e escreva o motivo no README. Em entrevista, "por que essa métrica?" é pergunta certa.
- **Separe o teste uma vez, com semente fixa, e salve os índices.** Se olhar o teste para decidir algo, ele deixou de ser teste.
- **Baselines prontos:** `DummyClassifier` e `DummyRegressor` do scikit-learn. Um modelo que não bate o Dummy não está aprendendo nada.
- **Dados brasileiros têm armadilhas:** vírgula como decimal (`decimal=","`), separador `;` e encoding `latin-1`. Teste isso no `read_csv` antes de achar que o arquivo está quebrado.
- **Cuidado com o tamanho:** microdados do ENEM têm milhões de linhas. Trabalhe com uma amostra (`nrows` ou `sample`) até o pipeline estar pronto.

## Autoteste

Responda sem consultar nada. Se travar, volte ao tópico. No fim, copie as perguntas para o Anki.

**1. Em fraude, precisão ou recall? Por quê?**

> Minha resposta:

**2. 99% no treino e 70% na validação: o que fazer?**

> Minha resposta:

**3. Por que não ajustar olhando o teste?**

> Minha resposta:

**4. O que a sigmoide faz na regressão logística?**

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
Check-in semana 04
Horas: __ de 25
Entrega: feita / parcial / não feita — link:
Autoteste: __ de 4 sem consultar
Travei em:
Quero mudar:
```
