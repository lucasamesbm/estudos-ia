# Semana 03 — Cálculo, gradiente descendente e SQL

**Início:** 28/12/2026 · **Meta:** ~15 h (semana de Ano-Novo) · **Bloco:** Base (3 de 3)

**Objetivo:** entender como um modelo aprende minimizando um erro com o gradiente, e consultar dados em SQL, que aparece em quase toda vaga.

> **Calendário:** 31/12 é réveillon e 01/01 é feriado. Estudo de segunda a quarta, com uma sessão curta na quinta de manhã. Sexta é folga.

## Tópicos

- [ ] Derivada: taxa de variação; a derivada de x² é 2x (T2 · P1)
- [ ] Derivada parcial e gradiente: vetor das derivadas parciais, aponta para a maior subida (T2 · P1)
- [ ] Regra da cadeia: base do backpropagation da semana 6 (T2 · P1)
- [ ] Gradiente descendente: `w = w - lr * grad`; efeito da learning rate (T3 · P3)
- [ ] Função de custo: MSE como medida de "quão errado" (T2 · P3)
- [ ] SQL básico: SELECT, WHERE, ORDER BY, GROUP BY + HAVING, JOIN inner e left (T2 · P2)
- [ ] SQL intermediário: subconsultas, CTE (WITH), window functions (ROW_NUMBER, RANK, LAG) (T1 · P2)

## Onde estudar

- **Ver:** 3Blue1Brown, *Essence of Calculus*, caps. 1 a 4.
- **Fazer:** SQLBolt, todas as lições interativas (~3 h).
- **Fazer:** Kaggle Learn, *Intro to SQL* e *Advanced SQL*.
- **Extra:** LeetCode, lista "SQL 50" (nível fácil).
- **Extra:** *Mode SQL Tutorial* ou *SQL Murder Mystery* (mystery.knightlab.com), um jeito divertido de praticar JOIN.

## Roteiro dia a dia

| Dia | Sessão | O que fazer | Feito |
| --- | --- | --- | --- |
| Seg 28/12 | 19h–22h | Revisar a semana 2. 3Blue1Brown Cálculo caps. 1 a 4. Derivar à mão x², 3x+2 e (2x+1)² usando a regra da cadeia. | [ ] |
| Ter 29/12 | 8h–11h30 | Derivar no papel o gradiente do MSE para `y = w*x + b` (∂/∂w e ∂/∂b). Implementar a regressão linear com gradiente descendente em NumPy. | [ ] |
| Ter 29/12 | 19h–21h30 | Gráfico do custo por iteração. Testar 3 learning rates (pequena, boa, grande demais) e plotar as três curvas. Comparar com o `LinearRegression` do scikit-learn. | [ ] |
| Qua 30/12 | 8h–11h30 | SQLBolt inteiro. Carregar o dataset da semana 1 no SQLite com `df.to_sql`. | [ ] |
| Qua 30/12 | 19h–21h30 | 10 perguntas em SQL sobre o dataset, 2 delas com window functions. Conferir 2 respostas refazendo em Pandas. | [ ] |
| Qui 31/12 | 8h–10h | Fechar o README. Autoteste e check-in curto. | [ ] |

Kaggle Learn SQL fica para o fim de semana ou para uma noite da semana 4, se der.

## Entrega da semana

- [ ] Regressão linear do zero com gradiente descendente + 10 consultas SQL sobre o dataset da semana 1.

Pronta quando:
- [ ] O `w` e o `b` do seu código batem com os do scikit-learn (até a 2ª ou 3ª casa decimal)
- [ ] Há um gráfico do custo caindo e um comparando as 3 learning rates
- [ ] As 10 consultas estão num arquivo `.sql` ou no notebook, cada uma com a pergunta em comentário

Link da entrega:

## Dicas que não estão no plano

- **Normalize o x antes do gradiente descendente.** Sem isso, a learning rate "boa" pode não existir. É o primeiro contato com o porquê de escalar features (volta na semana 4).
- **Confira o gradiente numericamente:** `(f(w + h) - f(w - h)) / (2h)` com `h = 1e-5` tem que bater com a sua derivada. Esse truque salva a semana 6.
- **DuckDB** roda SQL direto em cima de um DataFrame ou de um CSV (`duckdb.sql("select ... from df")`), sem montar banco. Vale conhecer: está aparecendo em vagas de dados.
- **Ordem de execução do SQL:** FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY. Explica WHERE vs HAVING e por que um alias do SELECT não funciona no WHERE.

## Autoteste

Responda sem consultar nada. Se travar, volte ao tópico. No fim, copie as perguntas para o Anki.

**1. O que acontece com uma learning rate grande demais?**

> Minha resposta:

**2. Por que andamos contra o gradiente?**

> Minha resposta:

**3. Qual a diferença entre WHERE e HAVING?**

> Minha resposta:

**4. Como pegar a venda mais recente de cada cliente?**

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
Check-in semana 03
Horas: __ de 15
Entrega: feita / parcial / não feita — link:
Autoteste: __ de 4 sem consultar
Travei em:
Quero mudar:
```
