# Semana 09 — LLMs e RAG

**Início:** 08/02/2027 · **Meta:** 25 h · **Bloco:** LLMs (1 de 2)

**Objetivo:** entender como um LLM funciona por dentro, num nível conceitual, e construir um RAG que responde com base em documentos e cita as fontes.

> **Carnaval:** 08/02 (segunda) e 09/02 (terça) são Carnaval, e 10/02 é Quarta de Cinzas. Escolha até a sexta da semana 8:
> - **A — estudar normal:** siga o roteiro abaixo. Se o estágio der folga, as tardes livres viram reserva para atrasos.
> - **B — folgar segunda e terça:** pule as linhas de seg e ter. O RAG sem framework (ter) passa para a quarta de manhã, a versão com framework vira Extra, e a meta da semana cai para ~16 h.

## Tópicos

- [ ] Tokens e embeddings: tokenização, janela de contexto, embedding como vetor de significado (T2 · P2)
- [ ] Transformer: self-attention em alto nível; encoder vs decoder; previsão do próximo token (T2 · P1)
- [ ] LLMs por API: system e user, temperatura, saída estruturada em JSON, custo por token (T1 · P2)
- [ ] Prompting: instruções claras, few-shot, contexto separado por tags, pedir raciocínio (T2 · P2)
- [ ] Busca vetorial: cosseno (semana 2!), Chroma ou pgvector, top-k (T2 · P2)
- [ ] Pipeline RAG: carregar → chunks → embeddings → indexar → buscar → prompt → resposta com citação (T2 · P3)
- [ ] Melhorias: tamanho e sobreposição de chunk, busca híbrida (BM25 + vetor), reranking, metadados (T1 · P2)
- [ ] Frameworks: LangChain ou LlamaIndex, o que facilitam e quando atrapalham (T1 · P2)

## Onde estudar

- **Ler:** *The Illustrated Transformer* (Jay Alammar).
- **Ver e fazer:** Hugging Face LLM Course, caps. 1 a 3.
- **Ver:** DeepLearning.AI, *ChatGPT Prompt Engineering for Developers* e *LangChain: Chat with Your Data* (cursos curtos e gratuitos).
- **Consultar:** documentação do provedor de LLM escolhido (mensagens, saídas estruturadas, embeddings) e o guia de prompt engineering da Anthropic.
- **Extra:** Karpathy, "Let's build GPT: from scratch, in code, spelled out".
- **Extra:** 3Blue1Brown, capítulos sobre transformers e atenção da série *Neural Networks*.

## Roteiro dia a dia

| Dia | Sessão | O que fazer | Feito |
| --- | --- | --- | --- |
| Seg 08/02 | 19h–22h | Revisar a semana 8. Illustrated Transformer. Escolher os documentos do Projeto 3 (ver `PROJETOS.md`) e baixar 10 a 30 PDFs. | [ ] |
| Ter 09/02 | 8h–11h30 | Chamar a API do LLM: mensagens, temperatura, saída em JSON, contar tokens e custo. Embeddings com sentence-transformers: cosseno entre 10 frases. | [ ] |
| Ter 09/02 | 19h–21h30 | **RAG sem framework (~100 linhas):** extrair texto dos PDFs, chunks, embeddings, busca com NumPy, prompt com os trechos, resposta citando a fonte. | [ ] |
| Qua 10/02 | 8h–11h30 | HF LLM Course cap. 1 + curso de prompt engineering. Melhorar o prompt do RAG: tags, "responda só com base no contexto", "diga quando não souber". | [ ] |
| Qua 10/02 | 19h–21h30 | Montar as **20 perguntas de avaliação** com a resposta esperada e o documento de origem. Rodar o RAG e marcar acertos à mão. | [ ] |
| Qui 11/02 | 8h–11h30 | Refazer o RAG com LangChain ou LlamaIndex + Chroma. Comparar código e resultado nas 20 perguntas. | [ ] |
| Qui 11/02 | 19h–21h30 | Melhorias: testar 2 tamanhos de chunk e busca híbrida (BM25 + vetor) ou reranking. Registrar o impacto nas 20 perguntas. | [ ] |
| Sex 12/02 | 8h–12h | README parte 1 com a tabela de avaliação. Autoteste e check-in. | [ ] |

## Entrega da semana

- [ ] Projeto 3 (parte 1): RAG sobre seus documentos com citação da fonte + 20 perguntas de avaliação.

Pronta quando:
- [ ] Toda resposta mostra de qual documento e página veio
- [ ] O RAG responde "não encontrei" para pelo menos 3 perguntas propositalmente fora dos documentos
- [ ] As 20 perguntas estão num arquivo (`eval/perguntas.jsonl` ou CSV) e a taxa de acerto está no README
- [ ] Nenhuma chave de API no Git (`.env` está no `.gitignore`)

Link da entrega:

## Dicas que não estão no plano

- **Embeddings em português:** os modelos ingleses mais populares (como `all-MiniLM-L6-v2`) vão mal em português. Use um multilíngue: `intfloat/multilingual-e5-small` ou `-base` (lembre dos prefixos `query:` e `passage:`), `BAAI/bge-m3` ou `paraphrase-multilingual-MiniLM-L12-v2`. Veja o ranking MTEB no Hugging Face.
- **PDF é a parte chata.** `pymupdf` extrai texto com número de página. PDFs escaneados precisam de OCR. Escolha documentos com texto selecionável.
- **Custo:** use o modelo mais barato do provedor durante o desenvolvimento (ex.: Claude Haiku) e coloque um limite de gasto no painel da API. **Ollama** roda modelos pequenos localmente, de graça, para testar o pipeline.
- **Chunk por estrutura:** em regulamentos e editais, cortar por artigo ou seção funciona melhor que cortar por número fixo de caracteres. É uma ótima "decisão técnica" para o README.
- **Separe as perguntas de avaliação em dois grupos:** 15 para ajustar e 5 que você só roda no fim. É o mesmo conceito de conjunto de teste da semana 4.

## Autoteste

Responda sem consultar nada. Se travar, volte ao tópico. No fim, copie as perguntas para o Anki.

**1. Por que não colocar todos os documentos no prompt?**

> Minha resposta:

**2. Chunk pequeno demais e grande demais: o que acontece?**

> Minha resposta:

**3. O que é alucinação e quanto o RAG resolve?**

> Minha resposta:

**4. Por que frases parecidas têm embeddings próximos?**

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
Check-in semana 09
Horas: __ de 25 (ou 16, se folgou no Carnaval)
Entrega: feita / parcial / não feita — link:
Autoteste: __ de 4 sem consultar
Travei em:
Quero mudar:
```
