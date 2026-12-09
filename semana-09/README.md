# Semana 09 — LLMs e RAG

**Início:** 08/02/2027 · **Meta:** 25 h · **Bloco:** LLMs (1 de 2)

**Objetivo:** entender como um LLM funciona por dentro, num nível conceitual, e construir um RAG que responde com base em documentos e cita as fontes.

> **Carnaval:** 08/02 (segunda) e 09/02 (terça) são Carnaval, e 10/02 é Quarta de Cinzas. Escolha até a sexta da semana 8:
> - **A — estudar normal:** siga o roteiro abaixo. Se o estágio der folga, as tardes livres viram reserva para atrasos.
> - **B — folgar segunda e terça:** pule as sessões de segunda e terça. A escolha dos documentos e o RAG sem framework passam para a quarta de manhã, a versão com framework vira Extra, e a meta da semana cai para ~16 h.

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

## Passo a passo diário

Cada sessão é uma lista para seguir de cima para baixo. Tipos de tarefa: `estudar` (ler ou assistir com anotações), `fazer` (exercício, pode consultar), `sozinho` (refazer sem consultar nada: é a prova de que aprendeu), `saber` (responder em voz alta, sem olhar) e `commit` (salvar no GitHub). Os minutos são uma estimativa: se estourar, siga a ordem de corte do `COMO-ESTUDAR.md`.

### Seg 08/02 · 19h–22h · Transformers e documentos do Projeto 3
- [ ] `sozinho` 15 min · Autoteste da semana 8.
- [ ] `estudar` 60 min · *The Illustrated Transformer* (Jay Alammar), com anotações: embeddings, self-attention, multi-head, encoder vs decoder.
- [ ] `fazer` 60 min · Escolher os documentos do Projeto 3 (ver `PROJETOS.md`) e baixar de 10 a 30 PDFs com texto selecionável. Anotar a fonte de cada um.
- [ ] `fazer` 30 min · Criar o repositório do Projeto 3, com `.env` no `.gitignore`.
- [ ] `saber` 10 min · Por que um LLM prevê o próximo token? O que é a janela de contexto?
- [ ] `commit` · Diário.

### Ter 09/02 · 8h–11h30 · API do LLM e embeddings
- [ ] `estudar` 40 min · Documentação do provedor escolhido: mensagens (system e user), temperatura, `max_tokens`, saída estruturada em JSON, preço por token.
- [ ] `fazer` 60 min · Script que chama a API, pede uma resposta em JSON e imprime os tokens de entrada e de saída e o custo estimado. Colocar limite de gasto no painel.
- [ ] `estudar` 30 min · sentence-transformers: como gerar embeddings. Escolher um modelo multilíngue (veja as dicas abaixo).
- [ ] `fazer` 60 min · Embeddings de 10 frases em português e matriz de cosseno (a sua função da semana 2!). Frases parecidas ficaram próximas?
- [ ] `saber` 10 min · Por que frases parecidas têm embeddings próximos?
- [ ] `commit` · Código enviado.

### Ter 09/02 · 19h–21h30 · RAG sem framework
- [ ] `fazer` 30 min · Extrair o texto dos PDFs com `pymupdf`, guardando arquivo e página de cada trecho.
- [ ] `fazer` 20 min · Chunks de ~800 caracteres com sobreposição de ~100.
- [ ] `fazer` 40 min · Embeddings de todos os chunks num array NumPy; busca top-5 por cosseno.
- [ ] `fazer` 40 min · Prompt com os trechos entre tags, a instrução "responda só com base no contexto e cite arquivo e página", chamada ao LLM.
- [ ] `fazer` 20 min · Testar com 5 perguntas.
- [ ] `commit` · `rag_simples.py` enviado.

### Qua 10/02 · 8h–11h30 · Prompting
- [ ] `estudar` 60 min · HF LLM Course cap. 1 (o que transformers fazem, encoder/decoder).
- [ ] `estudar` 60 min · Curso curto *ChatGPT Prompt Engineering for Developers* (DeepLearning.AI) e o guia de prompt engineering do provedor.
- [ ] `fazer` 60 min · Melhorar o prompt do RAG: tags para separar o contexto, few-shot com um exemplo de resposta citada, regra de dizer "não encontrei nos documentos".
- [ ] `saber` 10 min · Por que não colocar todos os documentos direto no prompt?
- [ ] `commit` · Código enviado.

### Qua 10/02 · 19h–21h30 · As 20 perguntas de avaliação
- [ ] `fazer` 70 min · Escrever 20 perguntas com a resposta esperada e o documento/página de origem em `eval/perguntas.jsonl`. Incluir 3 perguntas que **não** têm resposta nos documentos.
- [ ] `fazer` 10 min · Separar 5 perguntas como "trancadas": só rodam no fim.
- [ ] `fazer` 50 min · Rodar as 15 abertas no RAG e marcar à mão: certa, parcial, errada, citou a fonte certa?
- [ ] `commit` · Avaliação enviada.

### Qui 11/02 · 8h–11h30 · RAG com framework
- [ ] `estudar` 40 min · Curso curto *LangChain: Chat with Your Data* (ou o quickstart do LlamaIndex).
- [ ] `fazer` 100 min · Refazer o RAG com LangChain ou LlamaIndex + Chroma, usando o mesmo modelo de embeddings.
- [ ] `fazer` 30 min · Rodar as 15 perguntas e comparar com a versão sem framework: acerto, linhas de código, o que ficou mais fácil ou mais difícil.
- [ ] `saber` 10 min · O que acontece se o chunk for pequeno demais? E grande demais?
- [ ] `commit` · Código enviado.

### Qui 11/02 · 19h–21h30 · Melhorias de RAG
- [ ] `fazer` 50 min · Testar 2 tamanhos de chunk (ou chunk por artigo/seção) e anotar o efeito nas 15 perguntas.
- [ ] `fazer` 60 min · Busca híbrida (BM25 com `rank_bm25` + vetor) ou reranking com um cross-encoder. Medir o efeito.
- [ ] `fazer` 20 min · Atualizar a tabela de avaliação.
- [ ] `commit` · Diário.

### Sex 12/02 · 8h–12h · Fechamento
- [ ] `fazer` 30 min · Rodar as 5 perguntas trancadas na melhor versão. Anotar.
- [ ] `fazer` 90 min · README parte 1: problema, documentos, arquitetura do RAG, tabela de avaliação por versão, custo por pergunta.
- [ ] `sozinho` 30 min · Autoteste sem consultar.
- [ ] `fazer` 30 min · Retrospectiva, diário, check-in.
- [ ] `commit` · Markdown da semana enviado.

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
