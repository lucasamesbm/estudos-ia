# Semana 10 — Agentes

**Início:** 15/02/2027 · **Meta:** 25 h · **Bloco:** LLMs (2 de 2)

**Objetivo:** dar ferramentas ao LLM, controlar o fluxo do agente e medir se ele funciona, com o Projeto 3 no ar.

## Tópicos

- [ ] Tool calling: função descrita em JSON Schema; o modelo pede, seu código executa e devolve (T2 · P3)
- [ ] Loop do agente: pensar → agir → observar; limite de passos e tratamento de erros (T2 · P3)
- [ ] Workflow vs agente: quando um fluxo fixo (encadear, rotear) é melhor (T2 · P2)
- [ ] LangGraph: estado, nós e arestas, memória, aprovação humana (T1 · P2)
- [ ] MCP: protocolo para conectar ferramentas e dados a LLMs (T1 · P1)
- [ ] Avaliação: conjunto de teste, LLM como juiz, fidelidade e relevância, Ragas (T2 · P2)
- [ ] Custos e segurança: custo e latência por resposta, cache, prompt injection, confirmação antes de ações perigosas (T2 · P1)

## Onde estudar

- **Ler:** "Building effective agents" (Anthropic). Leia duas vezes: segunda e sexta.
- **Ver e fazer:** Hugging Face Agents Course, unidades 1 e 2.
- **Ver e fazer:** LangChain Academy, *Introduction to LangGraph*.
- **Ver:** DeepLearning.AI, *AI Agents in LangGraph*.
- **Consultar:** documentação de tool use do provedor, de prompt caching e do Ragas.
- **Extra:** documentação do MCP (modelcontextprotocol.io) e o tutorial de servidor em Python.

## Passo a passo diário

Cada sessão é uma lista para seguir de cima para baixo. Tipos de tarefa: `estudar` (ler ou assistir com anotações), `fazer` (exercício, pode consultar), `sozinho` (refazer sem consultar nada: é a prova de que aprendeu), `saber` (responder em voz alta, sem olhar) e `commit` (salvar no GitHub). Os minutos são uma estimativa: se estourar, siga a ordem de corte do `COMO-ESTUDAR.md`.

### Seg 15/02 · 19h–22h · Workflows e agentes
- [ ] `sozinho` 15 min · Autoteste da semana 9.
- [ ] `estudar` 60 min · "Building effective agents" (Anthropic): workflows (prompt chaining, routing, paralelização) vs agentes. Anotar cada padrão com um exemplo seu.
- [ ] `fazer` 60 min · Desenhar no papel o agente do Projeto 3: quais ferramentas (busca no RAG + 1 ou 2), quando ele para, o que exige confirmação.
- [ ] `fazer` 30 min · Escrever o JSON Schema de cada ferramenta.
- [ ] `saber` 10 min · Dê um caso em que um agente é pior que um fluxo fixo.
- [ ] `commit` · Diário com o desenho.

### Ter 16/02 · 8h–11h30 · Agente sem framework
- [ ] `estudar` 40 min · Documentação de tool use do provedor: como o modelo pede uma ferramenta e como devolver o resultado.
- [ ] `fazer` 120 min · `agente.py`: loop `while` com limite de passos, 2 ferramentas (busca no RAG + calculadora de prazos ou similar), tratamento de erro de ferramenta, log de cada passo.
- [ ] `fazer` 40 min · Testar 5 perguntas que precisam de ferramenta e 2 que não precisam.
- [ ] `saber` 10 min · Quem executa a ferramenta, o modelo ou o seu código?
- [ ] `commit` · Código enviado.

### Ter 16/02 · 19h–21h30 · Avaliar o agente
- [ ] `fazer` 80 min · Rodar as 15 perguntas no agente: acerto, custo médio e latência por pergunta.
- [ ] `fazer` 40 min · Tabela: RAG puro vs agente sem framework.
- [ ] `fazer` 20 min · Ler o log de 2 perguntas erradas e anotar onde o agente se perdeu.
- [ ] `commit` · Diário.

### Qua 17/02 · 8h–11h30 · LangGraph
- [ ] `fazer` 180 min · LangChain Academy, *Introduction to LangGraph*: estado, nós, arestas condicionais, memória, *human-in-the-loop*. Fazer os notebooks.
- [ ] `saber` 10 min · O que é o estado no LangGraph e para que serve um ponto de interrupção?
- [ ] `commit` · Notebooks enviados.

### Qua 17/02 · 19h–21h30 · Agente no LangGraph
- [ ] `fazer` 100 min · Refazer o agente no LangGraph, com um passo de aprovação humana antes de uma ação sensível.
- [ ] `fazer` 30 min · Rodar as 15 perguntas e adicionar a linha "LangGraph" na tabela.
- [ ] `commit` · Diário.

### Qui 18/02 · 8h–11h30 · Avaliação, custo e segurança
- [ ] `estudar` 40 min · LLM como juiz e métricas do Ragas (fidelidade, relevância da resposta, precisão do contexto).
- [ ] `fazer` 60 min · Juiz automático nas 15 perguntas. Conferir 10 à mão e anotar a concordância com o juiz.
- [ ] `fazer` 50 min · Prompt injection: esconder 3 instruções maliciosas num documento seu e ver se o agente obedece. Mitigar (separar contexto, regra no prompt, filtrar ferramentas) e testar de novo.
- [ ] `fazer` 30 min · Cache de prompt (se o provedor tiver) e o efeito no custo.
- [ ] `saber` 10 min · O que é prompt injection e como se proteger num RAG?
- [ ] `commit` · Código enviado.

### Qui 18/02 · 19h–21h30 · No ar
- [ ] `fazer` 60 min · API FastAPI do agente + Dockerfile, reaproveitando a semana 8.
- [ ] `fazer` 60 min · Demo Gradio no Spaces, com a chave como *secret* do Space, `max_tokens` baixo e limite de perguntas por sessão.
- [ ] `fazer` 10 min · Testar a demo em outro aparelho.
- [ ] `commit` · Diário.

### Sex 19/02 · 8h–12h · Fechamento
- [ ] `fazer` 20 min · Rodar as 5 perguntas trancadas na versão final.
- [ ] `fazer` 90 min · README do Projeto 3: arquitetura, tabela de avaliação com custo e latência por versão, seção "Segurança", limitações, como rodar.
- [ ] `sozinho` 30 min · Autoteste sem consultar.
- [ ] `fazer` 30 min · Retrospectiva, diário, check-in.
- [ ] `fazer` 60 min · Se sobrar: expor a busca do RAG como um servidor MCP (Extra).
- [ ] `commit` · Markdown da semana enviado.

## Entrega da semana

- [ ] Projeto 3 no ar: agente com RAG e ferramentas, API, demo e tabela de avaliação com custo.

Pronta quando:
- [ ] A tabela mostra, para cada versão (RAG puro, agente sem framework, LangGraph): acerto, custo médio e latência
- [ ] O agente para sozinho após N passos e trata erro de ferramenta sem quebrar
- [ ] A demo pública tem limite de uso (por exemplo, número de perguntas por sessão) para não estourar sua conta
- [ ] O README tem uma seção "Segurança" sobre prompt injection

Link da entrega:

## Dicas que não estão no plano

- **Comece pelo workflow, não pelo agente.** Se um fluxo fixo (buscar → responder) já acerta 90%, o agente precisa justificar o custo a mais. Essa comparação no README impressiona mais que o agente em si.
- **Proteja a demo:** limite de requisições, `max_tokens` baixo e limite de gasto no painel do provedor. Demo pública sem limite vira conta alta.
- **LLM como juiz tem viés:** valide o juiz conferindo 10 respostas à mão e anote a concordância.
- **Diferencial de portfólio:** expor a busca do seu RAG como um **servidor MCP** é pouco trabalho a mais (o SDK em Python tem poucas linhas) e é algo que poucos juniores têm. Faça se sobrar tempo, ou na Fase 2.
- **Observabilidade:** registre cada passo do agente (ferramenta chamada, entrada, saída, tokens) num log JSON. Ferramentas como Langfuse (tem plano gratuito e versão para rodar local) mostram isso numa interface.

## Autoteste

Responda sem consultar nada. Se travar, volte ao tópico. No fim, copie as perguntas para o Anki.

**1. Quem executa a ferramenta, o modelo ou seu código?**

> Minha resposta:

**2. Um caso em que um agente é pior que um fluxo fixo?**

> Minha resposta:

**3. Como saber se uma mudança no prompt melhorou?**

> Minha resposta:

**4. O que é prompt injection e como se proteger?**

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
Check-in semana 10
Horas: __ de 25
Entrega: feita / parcial / não feita — link:
Autoteste: __ de 4 sem consultar
Travei em:
Quero mudar:
```
