# Semana 01 — Ferramentas, NumPy e Pandas

**Início:** 14/12/2026 · **Meta:** 25 h · **Bloco:** Base (1 de 3)

**Objetivo:** carregar, limpar, explorar e visualizar qualquer tabela de dados, com o código versionado no GitHub.

## Tópicos

Níveis: T = teoria, P = prática (1 reconhecer/usar com consulta · 2 explicar/usar sozinho · 3 fundamentar/implementar do zero). Detalhes em `COMO-ESTUDAR.md`.

- [ ] Git e GitHub: add, commit, push, branch, .gitignore, README em Markdown (T1 · P2)
- [ ] Ambiente: uv ou venv, instalar pacotes, fixar versões no requirements.txt (T1 · P2)
- [ ] NumPy: arrays, shape, slicing, broadcasting, vetorização no lugar de for (T2 · P2)
- [ ] Pandas: read_csv, loc/iloc, filtros, groupby + agg, merge, nulos, tipos, datas (T2 · P2)
- [ ] Visualização: histograma, boxplot, dispersão, mapa de correlação, e qual usar (T1 · P2)
- [ ] EDA: perguntar algo aos dados, responder com um gráfico e escrever a conclusão (T2 · P2)

## Onde estudar

- **Fazer:** Kaggle Learn, cursos Pandas e Data Visualization (~4 h cada, com certificado).
- **Ver/ler:** *Python for Data Analysis*, 3ª ed. (Wes McKinney), caps. 4, 5, 7 e 9. Versão online gratuita: wesmckinney.com/book.
- **Fazer:** "NumPy: the absolute basics for beginners", na documentação do NumPy.
- **Fazer:** repositório "100 numpy exercises" (rougier), os 20 primeiros.
- **Extra:** *Pro Git*, caps. 1 a 3, ou GitHub Skills.

## Passo a passo diário

Cada sessão é uma lista para seguir de cima para baixo. Tipos de tarefa: `estudar` (ler ou assistir com anotações), `fazer` (exercício, pode consultar), `sozinho` (refazer sem consultar nada: é a prova de que aprendeu), `saber` (responder em voz alta, sem olhar) e `commit` (salvar no GitHub). Os minutos são uma estimativa: se estourar, siga a ordem de corte do `COMO-ESTUDAR.md`.

### Seg 14/12 · 19h–22h · Setup, Git e o repositório da semana
- [ ] `estudar` 40 min · *Pro Git* cap. 1 (inteiro, rápido) e cap. 2, seções 2.1 a 2.5: init, add, commit, status, log, diff, .gitignore, remotos.
- [ ] `fazer` 30 min · No `estudos-ia`: criar `semana-01/notebooks/`, um notebook vazio, `git add`, `git commit`, `git push`. Ver o commit no GitHub.
- [ ] `estudar` 30 min · *Pro Git* cap. 3, seções 3.1 a 3.3: o que é uma branch, `switch -c`, merge.
- [ ] `fazer` 30 min · Criar a branch `teste`, mudar o README, commit, voltar para a `main`, fazer merge, apagar a branch.
- [ ] `sozinho` 20 min · Sem olhar nada: criar outra branch, um commit e o merge. Anotar onde travou.
- [ ] `saber` 10 min · O que é a área de staging? Qual a diferença entre commit e push? Para que serve o `.gitignore`?
- [ ] `fazer` 20 min · Ler o roteiro inteiro desta semana e anotar dúvidas.
- [ ] `commit` · Diário da segunda preenchido.

### Ter 15/12 · 8h–11h30 · NumPy: arrays, shape e vetorização
- [ ] `estudar` 50 min · Guia "NumPy: the absolute basics for beginners", até "Indexing and slicing", digitando cada exemplo em `01-numpy.ipynb`.
- [ ] `estudar` 50 min · Continuação do guia: operações básicas, broadcasting, agregações (`sum`, `mean`, `max` com `axis`), `reshape`.
- [ ] `estudar` 50 min · McKinney cap. 4, partes de ndarray, indexação booleana, *fancy indexing* e funções universais.
- [ ] `fazer` 30 min · Criar uma matriz 5x4 de números aleatórios e: média por coluna, máximo por linha, valores acima da média viram 0, normalizar cada coluna (z-score) com broadcasting.
- [ ] `saber` 10 min · O que `axis=0` faz numa matriz? O que é broadcasting? Por que `arr[arr > 0]` funciona?
- [ ] `commit` · Notebook enviado.

### Ter 15/12 · 19h–21h30 · 100 numpy exercises (1 a 12)
- [ ] `fazer` 80 min · Exercícios 1 a 12 do repositório "100 numpy exercises", cada um num notebook `02-numpy-exercicios.ipynb`. Tente 10 min antes de olhar a dica (`hint`).
- [ ] `fazer` 30 min · Somar 1 milhão de números com um `for` e com `np.sum`, medindo os dois com `%timeit`. Escrever o resultado e o porquê num markdown.
- [ ] `sozinho` 20 min · Refazer, sem consultar, a normalização por coluna da manhã.
- [ ] `commit` · Exercícios enviados e diário da terça preenchido.

### Qua 16/12 · 8h–11h30 · Pandas: Series, DataFrame, loc e iloc
- [ ] `estudar` 60 min · McKinney cap. 5, partes de Series, DataFrame e índice, digitando em `03-pandas.ipynb`.
- [ ] `estudar` 50 min · McKinney cap. 5, seleção com `loc`/`iloc`, filtros, ordenação, `describe`, `value_counts`.
- [ ] `fazer` 50 min · Num CSV qualquer (por exemplo, o do Titanic): 5 filtros com `loc` (condições combinadas com `&` e `|`), 3 seleções com `iloc`, ordenar por 2 colunas.
- [ ] `saber` 10 min · Diferença entre `loc` e `iloc`. Por que `df[df.idade > 30 and df.sexo == "F"]` dá erro?
- [ ] `commit` · Notebook enviado.

### Qua 16/12 · 19h–21h30 · Kaggle Learn Pandas e escolha do dataset
- [ ] `fazer` 90 min · Kaggle Learn Pandas, lições 1 a 4 (criar, ler, indexar, resumir), com os exercícios de cada uma.
- [ ] `fazer` 40 min · Escolher o dataset da EDA (ver `RECURSOS.md`). Critérios: tem datas, categorias e números, e você tem curiosidade sobre ele. Baixar e salvar fora do Git (`data/`).
- [ ] `fazer` 10 min · Abrir com `read_csv` e rodar `info()`, `head()`, `describe()`.
- [ ] `commit` · Diário da quarta preenchido.

### Qui 17/12 · 8h–11h30 · Limpeza de dados e gráficos
- [ ] `estudar` 60 min · McKinney cap. 7: nulos (`isna`, `dropna`, `fillna`), duplicatas, `astype`, `map`, strings com `.str`, datas com `pd.to_datetime`.
- [ ] `estudar` 45 min · McKinney cap. 9: matplotlib (figura e eixos) e seaborn (`histplot`, `boxplot`, `scatterplot`, `heatmap`).
- [ ] `fazer` 45 min · Kaggle Learn Pandas, lições 5 e 6 (groupby, tipos e nulos).
- [ ] `fazer` 30 min · No seu dataset: tratar nulos, converter datas, criar a coluna `mes`. Rodar um `groupby(["mes", "categoria"])["valor"].mean()`.
- [ ] `saber` 10 min · Quando usar histograma, boxplot, dispersão e mapa de correlação?
- [ ] `commit` · Notebook de limpeza enviado.

### Qui 17/12 · 19h–21h30 · EDA: as 5 perguntas
- [ ] `fazer` 20 min · Escrever as 5 perguntas no README **antes** de fazer gráficos. Pelo menos 1 comparando grupos e 1 sobre o tempo.
- [ ] `fazer` 80 min · Responder às 5 perguntas, cada uma com um gráfico (título, eixos com unidade) e uma frase de conclusão abaixo.
- [ ] `fazer` 30 min · 100 numpy exercises, 13 a 20.
- [ ] `commit` · EDA parcial enviada.

### Sex 18/12 · 8h–12h · Entrega, autoteste e check-in
- [ ] `fazer` 60 min · Revisar a EDA: gráficos legíveis, conclusões claras, Kernel → Restart & Run All sem erro.
- [ ] `fazer` 45 min · README da entrega: fonte e licença dos dados, como baixar, as 5 perguntas e as respostas, um parágrafo em inglês.
- [ ] `sozinho` 30 min · Autoteste da semana, sem consultar.
- [ ] `fazer` 20 min · Retrospectiva e diário completos.
- [ ] `fazer` 15 min · Check-in com o Claude.
- [ ] `fazer` 30 min · Se sobrar tempo: Kaggle Learn Data Visualization (Extra).
- [ ] `commit` · Markdown da semana preenchido e enviado.

## Entrega da semana

- [ ] Análise exploratória de um dataset público: 5 perguntas, 5 gráficos e um README com as conclusões.

Pronta quando:
- [ ] O notebook roda do início ao fim (Kernel → Restart & Run All) sem erro
- [ ] Cada gráfico tem título, eixos com nome e unidade, e uma frase de conclusão logo abaixo
- [ ] O README explica de onde vêm os dados (com link e licença), as 5 perguntas e as respostas
- [ ] Os dados não estão no Git: o README diz como baixar

Link da entrega:

## Dicas que não estão no plano

- **Escreva as perguntas antes de abrir os dados.** Perguntas que nascem de olhar os gráficos tendem a ser triviais. Boas perguntas comparam grupos ("X é diferente entre A e B?") ou olham a evolução no tempo.
- **Comece toda EDA com `df.info()`, `df.describe()`, `df.isna().mean()` e `df.duplicated().sum()`.** Vira hábito em 1 semana e salva horas depois.
- **Datas:** use `pd.to_datetime` logo na leitura e `df.resample` / `dt.month`. Datas como texto são a fonte de bug mais comum.
- **`ydata-profiling`** gera um relatório automático da tabela. Use só *depois* de fazer a sua EDA à mão, para conferir o que deixou passar.
- **Commits:** mensagem no imperativo e curta ("adiciona limpeza de nulos"). Recrutadores olham o histórico.

## Autoteste

Responda sem consultar nada. Se travar, volte ao tópico. No fim, copie as perguntas para o Anki.

**1. Qual a diferença entre loc e iloc?**

> Minha resposta:

**2. Como achar a média de vendas por mês e categoria em uma linha?**

> Minha resposta:

**3. Por que vetorizar no NumPy é mais rápido que um for?**

> Minha resposta:

**4. Quando usar boxplot e quando usar histograma?**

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

## Check-in de sexta

Cole isto na conversa com o Claude (modelo completo em `CHECKIN.md`):

```text
Check-in semana 01
Horas: __ de 25
Entrega: feita / parcial / não feita — link:
Autoteste: __ de 4 sem consultar
Travei em:
Quero mudar:
```
