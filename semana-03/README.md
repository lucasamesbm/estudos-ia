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

## Passo a passo diário

Cada sessão é uma lista para seguir de cima para baixo. Tipos de tarefa: `estudar` (ler ou assistir com anotações), `fazer` (exercício, pode consultar), `sozinho` (refazer sem consultar nada: é a prova de que aprendeu), `saber` (responder em voz alta, sem olhar) e `commit` (salvar no GitHub). Os minutos são uma estimativa: se estourar, siga a ordem de corte do `COMO-ESTUDAR.md`.

### Seg 28/12 · 19h–22h · Derivadas
- [ ] `sozinho` 15 min · Autoteste da semana 2 de novo, sem olhar.
- [ ] `estudar` 70 min · 3Blue1Brown *Essence of Calculus*, caps. 1 a 4 (derivada, regras, regra da cadeia).
- [ ] `fazer` 40 min · No papel: derivadas de x², 3x+2, x³ - 2x e (2x+1)² (esta pela regra da cadeia).
- [ ] `fazer` 30 min · Conferir cada derivada numericamente em Python: `(f(x+h) - f(x-h)) / (2*h)` com `h = 1e-5`.
- [ ] `saber` 10 min · O que a derivada diz sobre uma função num ponto? O que é a regra da cadeia em uma frase?
- [ ] `commit` · Notebook e diário.

### Ter 29/12 · 8h–11h30 · Regressão linear com gradiente descendente
- [ ] `estudar` 30 min · Revisar: MSE = média de (y_previsto - y)². Gradiente = vetor das derivadas parciais.
- [ ] `fazer` 40 min · No papel: derivar ∂MSE/∂w e ∂MSE/∂b para `y = w*x + b`. Se travar mais de 30 min, pedir uma dica (não a resposta).
- [ ] `fazer` 30 min · Gerar dados sintéticos: x aleatório, y = 3x + 2 + ruído. Plotar.
- [ ] `fazer` 70 min · Implementar o loop: previsão → MSE → gradientes → `w -= lr * dw`, `b -= lr * db`. Guardar o custo a cada iteração. O w e o b se aproximam de 3 e 2?
- [ ] `fazer` 20 min · Conferir os seus gradientes com a derivada numérica.
- [ ] `commit` · Notebook enviado.

### Ter 29/12 · 19h–21h30 · Learning rate e comparação com o scikit-learn
- [ ] `fazer` 40 min · Rodar com 3 learning rates (muito pequena, boa, grande demais) e plotar as 3 curvas de custo no mesmo gráfico.
- [ ] `fazer` 30 min · Aplicar a regressão num par de colunas do dataset da semana 1 (normalizar o x antes).
- [ ] `fazer` 30 min · Comparar com `LinearRegression` do scikit-learn: w, b e MSE.
- [ ] `sozinho` 30 min · Num notebook novo, sem olhar o anterior, reescrever o loop do gradiente descendente.
- [ ] `commit` · Diário da terça.

### Qua 30/12 · 8h–11h30 · SQL do zero
- [ ] `fazer` 120 min · SQLBolt, todas as lições (SELECT, WHERE, ORDER BY, JOIN, agregações, GROUP BY, HAVING).
- [ ] `estudar` 30 min · Ordem de execução do SQL: FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY.
- [ ] `fazer` 30 min · Carregar o dataset da semana 1 no SQLite com `df.to_sql("tabela", conn)` e rodar 3 consultas simples via `pd.read_sql`.
- [ ] `saber` 10 min · Diferença entre WHERE e HAVING. Diferença entre INNER e LEFT JOIN.
- [ ] `commit` · Notebook enviado.

### Qua 30/12 · 19h–21h30 · 10 consultas, com window functions
- [ ] `estudar` 30 min · Window functions: `ROW_NUMBER() OVER (PARTITION BY ... ORDER BY ...)`, `RANK`, `LAG`. CTE com `WITH`.
- [ ] `fazer` 80 min · Escrever 10 perguntas sobre o dataset e responder em SQL. Pelo menos 2 com window function, 1 com CTE e 1 com HAVING.
- [ ] `fazer` 20 min · Refazer 2 das consultas em Pandas e conferir que dão o mesmo resultado.
- [ ] `commit` · Consultas enviadas e diário.

### Qui 31/12 · 8h–10h · Fechar a semana
- [ ] `sozinho` 20 min · Escrever, sem consultar, a consulta "venda mais recente de cada cliente".
- [ ] `sozinho` 30 min · Autoteste sem consultar.
- [ ] `fazer` 40 min · README da entrega, retrospectiva, check-in curto.
- [ ] `commit` · Markdown da semana preenchido e enviado. Feliz Ano-Novo.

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
