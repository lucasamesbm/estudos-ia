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

## Roteiro dia a dia

| Dia | Sessão | O que fazer | Feito |
| --- | --- | --- | --- |
| Seg 21/12 | 19h–22h | Revisar a semana 1 (refazer o autoteste). 3Blue1Brown caps. 1 a 4. Para cada vídeo, 3 linhas de resumo + o exemplo em NumPy no notebook `01-algebra.ipynb`. | [ ] |
| Ter 22/12 | 8h–11h30 | 3Blue1Brown caps. 5 a 9. Produto escalar, norma e multiplicação 2x2 à mão no papel, depois conferir em NumPy. | [ ] |
| Ter 22/12 | 19h–21h30 | Similaridade de cosseno do zero: transformar 5 frases em vetores de contagem de palavras e montar a matriz de similaridade. | [ ] |
| Qua 23/12 | 8h–11h30 | StatQuest (estatística descritiva, normal, p-valor) + Khan Academy. Estatística descritiva do dataset da semana 1. | [ ] |
| Qua 23/12 | 19h–21h30 | Bayes: resolver o teste médico no papel, depois simular com 1 milhão de pessoas em NumPy e comparar os dois resultados. | [ ] |
| Qui 24/12 | 8h–10h | Fechar o notebook e o README. Autoteste e check-in curto. | [ ] |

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
