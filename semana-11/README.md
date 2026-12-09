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

## Roteiro dia a dia

| Dia | Sessão | O que fazer | Feito |
| --- | --- | --- | --- |
| Seg 22/02 | 19h–22h | Revisar a semana 10. Ler "Common pitfalls" do scikit-learn e as Rules of ML 1 a 10. | [ ] |
| Ter 23/02 | 8h–11h30 | Made With ML (avaliação). **Caça ao vazamento** no Projeto 1: revisar split, pré-processamento e features. Se achar, corrigir e anotar a diferença na métrica. | [ ] |
| Ter 23/02 | 19h–21h30 | Incerteza: intervalo de confiança por bootstrap da métrica do Projeto 1. Mesma revisão de split no Projeto 2 (imagens quase iguais em treino e teste?). | [ ] |
| Qua 24/02 | 8h–11h30 | MLflow quickstart. Integrar ao Projeto 1: parâmetros, métricas, pipeline como artefato. Print da comparação de runs. | [ ] |
| Qua 24/02 | 19h–21h30 | Seção "Avaliação" do Projeto 1: baseline, métrica com intervalo, análise de erros, limitações. | [ ] |
| Qui 25/02 | 8h–11h30 | Seção "Avaliação" do Projeto 2 (métrica por classe, 10 erros, latência) e do Projeto 3 (20 perguntas, custo, falhas típicas). | [ ] |
| Qui 25/02 | 19h–21h30 | Reprodutibilidade nos 3 projetos: sementes, versões fixadas, um `Makefile` ou script com `make train` e `make test`. Rules of ML 11 a 20. | [ ] |
| Sex 26/02 | 8h–12h | Último dia de férias: conferir as 3 demos no ar. Autoteste e check-in. Planejar a semana 12 com as aulas. | [ ] |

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
