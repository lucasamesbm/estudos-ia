# Semana 11 — Avaliação e MLOps

**Início:** 22/02/2027 · **Meta:** 25 h · **Bloco:** Avaliação e MLOps

**Objetivo:** provar que os resultados são reais (a "métrica honesta") e que os experimentos são rastreáveis e reproduzíveis, nos 3 projetos.

> **Prioridade:** a seção "Avaliação" nos 3 READMEs vale mais que o MLflow nos 3 projetos. O MLflow é obrigatório em **um** projeto (o Projeto 1 é o mais fácil); nos outros dois é bônus.

## Tópicos

- [ ] Baseline: todo resultado comparado com algo simples (T2 · P2)
- [ ] Vazamento de dados: normalizar antes do split, mesma pessoa em treino e teste, usar o futuro (T3 · P2)
- [ ] Splits corretos: por tempo, por grupo (GroupKFold), estratificado (T2 · P2)
- [ ] Incerteza: desvio entre folds, intervalo de confiança por bootstrap (T2 · P1)
- [ ] Análise de erros: piores casos, erros agrupados por tipo, próximo experimento a partir deles (T2 · P2)
- [ ] MLflow: parâmetros, métricas, artefatos, comparar runs, model registry (T1 · P2)
- [ ] Reprodutibilidade: sementes, versões fixadas, noção de DVC, Makefile ou scripts (T2 · P2)
- [ ] Monitoramento: data drift e concept drift (T1 · P1)

## Onde estudar

- **Ler e fazer:** Made With ML (Goku Mohandas), módulos de avaliação, experiment tracking e testes.
- **Ler:** scikit-learn, "Common pitfalls and recommended practices".
- **Ler:** *Rules of Machine Learning* (Google, Martin Zinkevich), regras 1 a 20.
- **Fazer:** MLflow, quickstart de tracking.
- **Extra:** *Designing Machine Learning Systems* (Chip Huyen), caps. 6 e 8.
- **Extra:** Evidently AI, biblioteca e guias gratuitos sobre drift.

## Passo a passo diário

Cada sessão é uma lista para seguir de cima para baixo. Tipos de tarefa: `estudar` (ler ou assistir com anotações), `fazer` (exercício, pode consultar), `sozinho` (refazer sem consultar nada: é a prova de que aprendeu), `saber` (responder em voz alta, sem olhar) e `commit` (salvar no GitHub). Os minutos são uma estimativa: se estourar, siga a ordem de corte do `COMO-ESTUDAR.md`.

### Seg 22/02 · 19h–22h · Armadilhas
- [ ] `sozinho` 15 min · Autoteste da semana 10.
- [ ] `estudar` 60 min · scikit-learn "Common pitfalls and recommended practices" (vazamento de dados, aleatoriedade).
- [ ] `estudar` 60 min · *Rules of Machine Learning* (Google), regras 1 a 10.
- [ ] `fazer` 30 min · Listar, para cada projeto, 2 lugares onde poderia haver vazamento.
- [ ] `saber` 10 min · Dê dois exemplos de vazamento de dados.
- [ ] `commit` · Diário.

### Ter 23/02 · 8h–11h30 · Caça ao vazamento no Projeto 1
- [ ] `estudar` 60 min · Made With ML, módulo de avaliação.
- [ ] `fazer` 90 min · Projeto 1: revisar split, pré-processamento (tudo dentro do `Pipeline`?), features que usam informação do futuro ou do alvo. Se achar, corrigir e anotar a diferença na métrica.
- [ ] `fazer` 40 min · O split certo para o problema: aleatório, estratificado, por tempo ou por grupo (`GroupKFold`)? Justificar no README.
- [ ] `saber` 10 min · Por que split aleatório é errado em previsão de vendas?
- [ ] `commit` · Projeto 1 enviado.

### Ter 23/02 · 19h–21h30 · Incerteza
- [ ] `fazer` 60 min · Intervalo de confiança por bootstrap da métrica de teste do Projeto 1 (1.000 reamostragens).
- [ ] `fazer` 50 min · Projeto 2: procurar imagens quase iguais em treino e teste (mesma fonte, mesmo vídeo). Anotar o achado.
- [ ] `fazer` 20 min · Anotar no README de cada um: métrica ± desvio entre folds e o intervalo.
- [ ] `commit` · Diário.

### Qua 24/02 · 8h–11h30 · MLflow
- [ ] `fazer` 60 min · Quickstart de tracking do MLflow.
- [ ] `fazer` 100 min · Integrar ao Projeto 1: `log_params`, `log_metric`, o pipeline como artefato. Rodar 5 experimentos e comparar na interface (`mlflow ui`).
- [ ] `fazer` 20 min · Print da comparação de runs no README.
- [ ] `saber` 10 min · Para que serve o model registry?
- [ ] `commit` · Projeto 1 enviado.

### Qua 24/02 · 19h–21h30 · Avaliação do Projeto 1
- [ ] `fazer` 110 min · Seção "Evaluation" do Projeto 1: baseline, métrica com intervalo, análise dos 10 piores casos agrupados por tipo de erro, limitações.
- [ ] `fazer` 20 min · Revisar como um recrutador: está claro em 1 minuto?
- [ ] `commit` · Diário.

### Qui 25/02 · 8h–11h30 · Avaliação dos Projetos 2 e 3
- [ ] `fazer` 100 min · Projeto 2: seção "Evaluation" com métrica por classe, os 10 erros, latência e o achado de vazamento (se houve).
- [ ] `fazer` 100 min · Projeto 3: seção "Evaluation" com as 20 perguntas, a concordância do juiz, custo, falhas típicas e prompt injection.
- [ ] `saber` 10 min · Seu modelo deu F1 de 0,91. Como você prova que é confiável?
- [ ] `commit` · Projetos enviados.

### Qui 25/02 · 19h–21h30 · Reprodutibilidade
- [ ] `fazer` 90 min · Nos 3 projetos: sementes fixas, versões fixadas no `requirements.txt`, e um `Makefile` (ou script) com `make train` e `make test`.
- [ ] `estudar` 30 min · *Rules of ML* 11 a 20. Ler sobre data drift e concept drift (Evidently AI ou Chip Huyen cap. 8).
- [ ] `saber` 10 min · Depois do deploy, como você percebe que o modelo começou a piorar?
- [ ] `commit` · Diário.

### Sex 26/02 · 8h–12h · Último dia de férias
- [ ] `fazer` 40 min · Abrir as 3 demos e conferir que funcionam. Consertar o que quebrou.
- [ ] `fazer` 30 min · Clonar cada projeto numa pasta nova e treinar com o comando do README. Funcionou de primeira?
- [ ] `sozinho` 30 min · Autoteste sem consultar.
- [ ] `fazer` 40 min · Retrospectiva, diário, check-in.
- [ ] `fazer` 30 min · Montar a semana 12 em volta da grade das aulas: em que dias e horários cabem os 5 blocos?
- [ ] `commit` · Markdown da semana enviado.

## Entrega da semana

- [ ] Os 3 projetos com MLflow e uma seção "Avaliação" no README.

Pronta quando:
- [ ] Os 3 READMEs têm a seção "Avaliação" com baseline, métrica com variação, análise de erros e limitações
- [ ] Pelo menos 1 projeto tem MLflow com o print da comparação de runs no README
- [ ] Cada projeto treina do zero com um comando documentado

Link da entrega:

## Dicas que não estão no plano

- **Vazamento em visão:** frames do mesmo vídeo ou fotos do mesmo objeto em treino e teste inflam a métrica. Separe por vídeo, objeto ou fonte. Você vê isso no estágio; use como exemplo de entrevista.
- **Vazamento em RAG:** se você ajustou o prompt olhando as 20 perguntas, elas viraram conjunto de treino. Por isso as 5 perguntas "trancadas" da semana 9.
- **MLflow local basta:** `mlflow ui` lê a pasta `mlruns/` (já no `.gitignore`). Não precisa servidor.
- **"Limitações" é a seção que mais gera conversa em entrevista.** Escrever onde o modelo falha mostra maturidade, não fraqueza.

## Autoteste

Responda sem consultar nada. Se travar, volte ao tópico. No fim, copie as perguntas para o Anki.

**1. Dois exemplos de vazamento de dados?**

> Minha resposta:

**2. F1 de 0,91: como provar que é confiável?**

> Minha resposta:

**3. Por que split aleatório é errado em previsão de vendas?**

> Minha resposta:

**4. Como perceber que o modelo piorou depois do deploy?**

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
Check-in semana 11
Horas: __ de 25
Entrega: feita / parcial / não feita — link:
Autoteste: __ de 4 sem consultar
Travei em:
Quero mudar:
```
