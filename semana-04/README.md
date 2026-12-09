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

## Passo a passo diário

Cada sessão é uma lista para seguir de cima para baixo. Tipos de tarefa: `estudar` (ler ou assistir com anotações), `fazer` (exercício, pode consultar), `sozinho` (refazer sem consultar nada: é a prova de que aprendeu), `saber` (responder em voz alta, sem olhar) e `commit` (salvar no GitHub). Os minutos são uma estimativa: se estourar, siga a ordem de corte do `COMO-ESTUDAR.md`.

### Seg 04/01 · 19h–22h · Revisão e panorama de ML
- [ ] `sozinho` 20 min · Autotestes das semanas 2 e 3, sem olhar.
- [ ] `estudar` 90 min · Andrew Ng, curso 1, semana 1 em 1,5x: o que é ML, supervisionado vs não supervisionado, regressão linear, custo, gradiente descendente (você já fez à mão!).
- [ ] `fazer` 30 min · Ler o `PROJETOS.md` e listar 3 datasets candidatos ao Projeto 1.
- [ ] `saber` 10 min · Dê um exemplo real de regressão, de classificação e de aprendizado não supervisionado.
- [ ] `commit` · Diário da segunda.

### Ter 05/01 · 8h–11h30 · Géron cap. 2, parte 1
- [ ] `estudar` 30 min · Géron cap. 2: enquadrar o problema e escolher a métrica.
- [ ] `fazer` 90 min · Digitar o código: baixar o dataset de imóveis da Califórnia, explorar, criar o conjunto de teste (com e sem estratificação), visualizar dados geográficos, correlações.
- [ ] `fazer` 60 min · Preparação: tratar nulos com `SimpleImputer`, `OneHotEncoder`, escala, e o primeiro `Pipeline`.
- [ ] `saber` 10 min · Por que separar o teste logo no começo? O que o `stratify` garante?
- [ ] `commit` · Notebook enviado.

### Ter 05/01 · 19h–21h30 · Géron cap. 2, parte 2
- [ ] `fazer` 90 min · Treinar regressão linear, árvore e Random Forest; validação cruzada com `cross_val_score`; ajuste fino com `GridSearchCV`; avaliar uma única vez no teste.
- [ ] `fazer` 30 min · Montar uma tabela: modelo, RMSE médio, desvio entre os folds.
- [ ] `saber` 10 min · Por que um único split pode mentir? O que o desvio entre os folds diz?
- [ ] `commit` · Diário da terça.

### Qua 06/01 · 8h–11h30 · Classificação e métricas
- [ ] `estudar` 90 min · Géron cap. 3 (MNIST): matriz de confusão, precisão, recall, F1, trade-off precisão/recall, curva ROC.
- [ ] `estudar` 30 min · StatQuest: matriz de confusão, sensibilidade e especificidade, ROC e AUC.
- [ ] `fazer` 60 min · Calcular precisão, recall e F1 **à mão** a partir de uma matriz de confusão do notebook, e conferir com o scikit-learn.
- [ ] `saber` 10 min · Por que acurácia engana com classes desbalanceadas? Em fraude, precisão ou recall?
- [ ] `commit` · Notebook enviado.

### Qua 06/01 · 19h–21h30 · Regressão logística do zero e o dataset do Projeto 1
- [ ] `fazer` 70 min · Regressão logística do zero: sigmoide, log-loss, gradiente (reaproveitando a semana 3). Testar num dataset simples e comparar com `LogisticRegression`.
- [ ] `fazer` 40 min · **Decidir o dataset do Projeto 1** entre os 3 candidatos. Escrever num rascunho: problema em uma frase, coluna-alvo, métrica e por quê.
- [ ] `saber` 10 min · O que a sigmoide faz? Por que não usar MSE na classificação?
- [ ] `commit` · Diário da quarta.

### Qui 07/01 · 8h–11h30 · Overfitting, regularização e KNN
- [ ] `estudar` 60 min · Géron cap. 4: curvas de aprendizado, Ridge (L2), Lasso (L1), early stopping.
- [ ] `estudar` 40 min · Andrew Ng, curso 1, semana 3: overfitting e regularização. StatQuest: viés e variância.
- [ ] `fazer` 50 min · KNN com e sem `StandardScaler` no mesmo dataset; comparar a acurácia e explicar a diferença.
- [ ] `fazer` 30 min · Plotar uma curva de aprendizado e dizer se o modelo tem viés ou variância alta.
- [ ] `saber` 10 min · 99% no treino e 70% na validação: o que está acontecendo e o que fazer?
- [ ] `commit` · Notebook enviado.

### Qui 07/01 · 19h–21h30 · Projeto 1 começa
- [ ] `fazer` 20 min · Criar o repositório do Projeto 1 (`README`, `.gitignore`, `requirements.txt`, `notebooks/`, `src/`).
- [ ] `fazer` 30 min · Baixar os dados, ler, tratar o encoding/separador e salvar uma amostra se for grande.
- [ ] `fazer` 40 min · Separar o teste (semente fixa, `stratify` se for classificação) e salvar os índices. Não olhar mais para ele.
- [ ] `fazer` 50 min · EDA rápida no treino: distribuição do alvo, nulos, 3 gráficos principais.
- [ ] `commit` · Primeiro commit do Projeto 1.

### Sex 08/01 · 8h–12h · Baseline e dois modelos
- [ ] `fazer` 30 min · Baseline com `DummyClassifier` ou `DummyRegressor`.
- [ ] `fazer` 90 min · Dois modelos (por exemplo, regressão linear/logística e KNN ou árvore) num `Pipeline`, avaliados com validação cruzada de 5 folds.
- [ ] `fazer` 30 min · Tabela no README: modelo, métrica média ± desvio. README com problema, métrica e por quê.
- [ ] `sozinho` 30 min · Autoteste sem consultar.
- [ ] `fazer` 40 min · Retrospectiva, diário e check-in.
- [ ] `commit` · Projeto 1 e markdown da semana enviados.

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
