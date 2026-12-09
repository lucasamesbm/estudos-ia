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

## Roteiro dia a dia

| Dia | Sessão | O que fazer | Feito |
| --- | --- | --- | --- |
| Seg 14/12 | 19h–22h | Revisar a semana 0. Ler este roteiro. Git na prática: criar `semana-01/notebooks/`, fazer commit, criar uma branch, fazer merge. Ler os caps. 1 a 3 do Pro Git por cima. | [ ] |
| Ter 15/12 | 8h–11h30 | NumPy: guia "absolute basics" + McKinney cap. 4, digitando todos os exemplos num notebook `01-numpy.ipynb`. Foco em shape, slicing e broadcasting. | [ ] |
| Ter 15/12 | 19h–21h30 | 100 numpy exercises, do 1 ao 12. Medir um for contra a versão vetorizada com `%timeit`. | [ ] |
| Qua 16/12 | 8h–11h30 | Pandas: McKinney cap. 5 (Series, DataFrame, loc/iloc, filtros) num notebook `02-pandas.ipynb`. | [ ] |
| Qua 16/12 | 19h–21h30 | Kaggle Learn Pandas, lições 1 a 4. Escolher o dataset da EDA (ver `RECURSOS.md`). | [ ] |
| Qui 17/12 | 8h–11h30 | McKinney cap. 7 (limpeza: nulos, duplicatas, tipos, strings, datas) e cap. 9 (gráficos). Kaggle Learn Pandas, lições 5 e 6. | [ ] |
| Qui 17/12 | 19h–21h30 | Kaggle Data Visualization (o que der). Começar a EDA: carregar, limpar e escrever as 5 perguntas. 100 numpy exercises, do 13 ao 20. | [ ] |
| Sex 18/12 | 8h–12h | Fechar a EDA: 5 gráficos, conclusões e README. Autoteste. Retrospectiva. Check-in. | [ ] |

Se sobrar tempo no fim de semana, termine o Kaggle Data Visualization. Se não sobrar, ele vira Extra e não atrasa nada.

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
