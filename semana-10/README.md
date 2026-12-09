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

## Roteiro dia a dia

| Dia | Sessão | O que fazer | Feito |
| --- | --- | --- | --- |
| Seg 15/02 | 19h–22h | Revisar a semana 9. Ler "Building effective agents". Desenhar no papel o que o agente do Projeto 3 vai fazer e quais ferramentas terá. | [ ] |
| Ter 16/02 | 8h–11h30 | Tool calling na documentação do provedor. **Agente sem framework:** loop `while` com 2 ferramentas (busca no RAG + uma outra), limite de passos e tratamento de erro. | [ ] |
| Ter 16/02 | 19h–21h30 | Rodar as 20 perguntas no agente. Registrar acerto, custo médio e latência por pergunta. | [ ] |
| Qua 17/02 | 8h–11h30 | LangChain Academy (LangGraph): estado, nós, arestas, memória. | [ ] |
| Qua 17/02 | 19h–21h30 | Refazer o agente no LangGraph, com um passo de aprovação humana. Comparar com a versão sem framework. | [ ] |
| Qui 18/02 | 8h–11h30 | Avaliação: LLM como juiz ou Ragas (fidelidade, relevância). Prompt injection: testar 3 ataques num documento seu e mitigar. Cache de prompt. | [ ] |
| Qui 18/02 | 19h–21h30 | API FastAPI do agente + Dockerfile (reaproveitar a semana 8). Demo Gradio no Spaces, com a chave como *secret* do Space. | [ ] |
| Sex 19/02 | 8h–12h | README com a tabela de avaliação e custo por pergunta. Autoteste e check-in. | [ ] |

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
