# Semana 02 — Álgebra linear, estatística e probabilidade

**Início:** 21/12/2026 · **Meta:** ~15 h (semana de Natal) · **Bloco:** Base (2 de 3)

**Objetivo:** entender a matemática que aparece em todo modelo, sem decorar fórmula, traduzindo cada conceito em NumPy.

> **Calendário:** 24/12 é véspera de Natal e 25/12 é feriado. O estudo fica concentrado de segunda a quarta, e a quinta tem só uma sessão curta de manhã para fechar a semana. Sexta é folga.

## Tópicos

- [ ] Vetores e matrizes: linha da tabela = vetor, tabela = matriz, multiplicação com @ (T2 · P2)
- [ ] Produto escalar e norma: medem semelhança; base da similaridade de cosseno do RAG (T2 · P3)
- [ ] Transformações lineares: matriz gira, escala ou projeta; intuição de autovetor (T1 · P1)
- [ ] Estatística descritiva: média, mediana, desvio padrão, percentis, correlação ≠ causalidade (T2 · P2)
- [ ] Distribuições: normal, binomial, uniforme; z-score (T2 · P1)
- [ ] Probabilidade condicional e Bayes: teste médico com falso positivo (T2 · P1)
- [ ] Inferência: amostra vs população, intervalo de confiança, ideia de p-valor (T1 · P1)

## Onde estudar

- **Ver:** 3Blue1Brown, *Essence of Linear Algebra*, caps. 1 a 9 (~2 h no total; tem legenda em português).
- **Ver:** StatQuest, playlist de fundamentos de estatística: histogramas, média e variância, distribuição normal, p-valores.
- **Fazer:** Khan Academy, *Estatística e probabilidade* (em português), unidades de estatística descritiva e probabilidade.
- **Extra:** *Mathematics for Machine Learning* (Deisenroth, Faisal e Ong), PDF gratuito, cap. 2.
- **Extra:** *Seeing Theory* (seeing-theory.brown.edu), visualizações interativas de probabilidade. Ótimo para Bayes.

## Passo a passo diário

Cada sessão é uma lista para seguir de cima para baixo. Tipos de tarefa: `estudar` (ler ou assistir com anotações), `fazer` (exercício, pode consultar), `sozinho` (refazer sem consultar nada: é a prova de que aprendeu), `saber` (responder em voz alta, sem olhar) e `commit` (salvar no GitHub). Os minutos são uma estimativa: se estourar, siga a ordem de corte do `COMO-ESTUDAR.md`.

### Seg 21/12 · 19h–22h · Revisão e vetores
- [ ] `sozinho` 20 min · Refazer o autoteste da semana 1 sem olhar. Errou alguma? Revisar só esse tópico.
- [ ] `estudar` 60 min · 3Blue1Brown *Essence of Linear Algebra*, caps. 1 a 4 (vetores, combinações lineares, transformações, multiplicação de matrizes). Pausar e desenhar no papel.
- [ ] `fazer` 60 min · Em `01-algebra.ipynb`, para cada vídeo: 3 linhas de resumo + o exemplo em NumPy (somar vetores, escalar, aplicar uma matriz 2x2 a um vetor e plotar antes e depois).
- [ ] `saber` 10 min · O que uma matriz faz com um vetor? Por que a ordem importa em A @ B?
- [ ] `commit` · Notebook e diário.

### Ter 22/12 · 8h–11h30 · Produto escalar, norma e o resto da série
- [ ] `estudar` 70 min · 3Blue1Brown caps. 5 a 9 (determinante, inversa, posto, matrizes não quadradas, produto escalar).
- [ ] `fazer` 40 min · No papel: produto escalar de [1,2,3]·[4,5,6], norma de [3,4], multiplicação de duas matrizes 2x2. Depois conferir com `np.dot`, `np.linalg.norm` e `@`.
- [ ] `fazer` 40 min · Escrever a função `cosseno(a, b)` do zero e testar com vetores iguais, opostos e perpendiculares.
- [ ] `fazer` 30 min · Prever no papel o shape de 5 multiplicações, como (3x4)@(4x2), e conferir no NumPy.
- [ ] `saber` 10 min · O que o produto escalar diz sobre dois vetores? Quando o cosseno é 0, 1 e -1?
- [ ] `commit` · Notebook enviado.

### Ter 22/12 · 19h–21h30 · Similaridade de cosseno entre frases
- [ ] `fazer` 60 min · Escolher 6 frases (2 sobre futebol, 2 sobre comida, 2 sobre programação). Montar o vocabulário e transformar cada frase num vetor de contagem de palavras, só com Python e NumPy.
- [ ] `fazer` 40 min · Matriz 6x6 de similaridade com a sua `cosseno`. Plotar com `sns.heatmap`. As frases do mesmo tema ficaram parecidas?
- [ ] `fazer` 20 min · Conferir com `CountVectorizer` e `cosine_similarity` do scikit-learn.
- [ ] `saber` 10 min · Por que "o cachorro mordeu o homem" e "o homem mordeu o cachorro" dão similaridade 1 aqui? (Isso volta na semana 9.)
- [ ] `commit` · Diário da terça.

### Qua 23/12 · 8h–11h30 · Estatística descritiva e distribuições
- [ ] `estudar` 60 min · StatQuest: histogramas, média/variância/desvio padrão, distribuição normal, quantis e percentis.
- [ ] `estudar` 40 min · Khan Academy (em português): medidas de tendência central e de dispersão, com os exercícios.
- [ ] `fazer` 50 min · No dataset da semana 1: média, mediana, desvio padrão, percentis 25/50/75 e correlação entre as colunas numéricas. Comentar onde média e mediana divergem e por quê.
- [ ] `fazer` 20 min · Gerar 10.000 números de uma normal, uma uniforme e uma binomial com NumPy e plotar os histogramas. Calcular o z-score de um valor.
- [ ] `saber` 10 min · Por que a mediana é melhor que a média para salários? O que é z-score?
- [ ] `commit` · Notebook enviado.

### Qua 23/12 · 19h–21h30 · Bayes no papel e em simulação
- [ ] `estudar` 30 min · StatQuest ou Khan Academy: probabilidade condicional e teorema de Bayes. Opcional: *Seeing Theory*, capítulo de Bayes.
- [ ] `fazer` 30 min · No papel, por frequência: de 10.000 pessoas, 1% doentes, teste com 99% de acerto. Quantos positivos? Quantos desses estão doentes?
- [ ] `fazer` 50 min · Simular com NumPy: 1 milhão de pessoas, sortear quem está doente, sortear o resultado do teste, calcular P(doente | positivo). Comparar com a conta do papel.
- [ ] `fazer` 30 min · Mudar a prevalência para 10% e 0,1% e anotar como a resposta muda.
- [ ] `commit` · Diário da quarta.

### Qui 24/12 · 8h–10h · Fechar a semana
- [ ] `fazer` 40 min · Organizar o notebook "matemática para ML": cosseno, estatística descritiva e Bayes, cada parte com uma explicação sua.
- [ ] `sozinho` 30 min · Autoteste sem consultar.
- [ ] `fazer` 30 min · README, retrospectiva, check-in curto.
- [ ] `commit` · Markdown da semana preenchido e enviado. Bom Natal.

## Entrega da semana

- [ ] Notebook "matemática para ML": similaridade de cosseno, estatística descritiva e uma simulação de Bayes.

Pronta quando:
- [ ] A similaridade de cosseno foi feita do zero (só NumPy) e conferida com `sklearn.metrics.pairwise.cosine_similarity`
- [ ] A simulação de Bayes bate com a conta feita à mão (até a 2ª casa decimal)
- [ ] Cada seção tem uma explicação curta escrita por você, como se fosse para um colega

Link da entrega:

## Dicas que não estão no plano

- **Formato antes de tudo:** antes de qualquer `@`, escreva o shape esperado num comentário (`# (100, 3) @ (3,) -> (100,)`). Metade dos bugs de ML é de shape.
- **Bayes por frequência:** em vez da fórmula, pense em "de 10.000 pessoas, quantas...". É assim que se explica numa entrevista.
- **Correlação ≠ causalidade:** procure o site *Spurious Correlations* (Tyler Vigen). Bom exemplo para citar.
- **Não trave na matemática.** O nível exigido aqui é intuição + código. Se um vídeo não entrar, siga em frente e volte no fim de semana.

## Autoteste

Responda sem consultar nada. Se travar, volte ao tópico. No fim, copie as perguntas para o Anki.

**1. O que o produto escalar diz sobre dois vetores?**

> Minha resposta:

**2. Por que a mediana é melhor que a média para salários?**

> Minha resposta:

**3. Teste 99% preciso, doença em 1%: um positivo é alarmante?**

> Minha resposta:

**4. Qual o formato de (3x4) @ (4x2)?**

> Minha resposta:

## Diário

| Dia | Horas | O que fiz | Onde travei |
| --- | --- | --- | --- |
| Seg | | | |
| Ter | | | |
| Qua | | | |
| Qui | | | |
| **Total** | | | |

## Retrospectiva

- O que funcionou:
- O que mudo na próxima semana:

## Check-in

```text
Check-in semana 02
Horas: __ de 15
Entrega: feita / parcial / não feita — link:
Autoteste: __ de 4 sem consultar
Travei em:
Quero mudar:
```
