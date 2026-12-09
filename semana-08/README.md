# Semana 08 — Deploy

**Início:** 01/02/2027 · **Meta:** 25 h · **Bloco:** Deep learning e visão (3 de 3)

**Objetivo:** transformar o modelo num serviço que outra pessoa usa por um link. É o que separa um notebook de um modelo no ar.

## Tópicos

- [ ] Código de produção: módulos em `src/`, config em arquivo, logging no lugar de print (T1 · P2)
- [ ] APIs REST: GET vs POST, JSON, status 200, 400, 422, 500 (T2 · P2)
- [ ] FastAPI: rota `/predict`, Pydantic, upload de imagem, modelo carregado uma vez na inicialização (T1 · P2)
- [ ] Docker: Dockerfile, imagem vs container, build, run, portas, `python:3.x-slim` (T2 · P2)
- [ ] Demos: Gradio ou Streamlit no Hugging Face Spaces (T1 · P2)
- [ ] Exportação: salvar pesos, ONNX, latência em CPU (T1 · P1)
- [ ] Testes: pytest no pré-processamento e na rota da API (T1 · P2)

## Onde estudar

- **Fazer:** documentação do FastAPI, *Tutorial — User Guide* até "Request Files" (tem em português).
- **Fazer:** documentação do Docker, *Get started*.
- **Fazer:** quickstart do Gradio e guia do Hugging Face Spaces.
- **Consultar:** exportação ONNX da Ultralytics e *Get started* do pytest.
- **Extra:** *Full Stack Deep Learning*, aulas de deploy.

## Passo a passo diário

Cada sessão é uma lista para seguir de cima para baixo. Tipos de tarefa: `estudar` (ler ou assistir com anotações), `fazer` (exercício, pode consultar), `sozinho` (refazer sem consultar nada: é a prova de que aprendeu), `saber` (responder em voz alta, sem olhar) e `commit` (salvar no GitHub). Os minutos são uma estimativa: se estourar, siga a ordem de corte do `COMO-ESTUDAR.md`.

### Seg 01/02 · 19h–22h · FastAPI do zero
- [ ] `sozinho` 15 min · Autoteste da semana 7.
- [ ] `fazer` 30 min · Instalar o Docker e rodar `docker run hello-world`.
- [ ] `estudar` 90 min · FastAPI *Tutorial — User Guide*: First Steps, Path Parameters, Query Parameters, Request Body. Digitar cada exemplo.
- [ ] `fazer` 30 min · API "hello world" com `GET /health` e `POST /soma` (corpo com Pydantic). Testar em `/docs`.
- [ ] `saber` 10 min · Diferença entre GET e POST. O que significam 200, 400, 422 e 500?
- [ ] `commit` · Diário.

### Ter 02/02 · 8h–11h30 · Servindo um modelo
- [ ] `estudar` 50 min · FastAPI: Request Files (upload), Response Model, e o `lifespan` para carregar coisas na inicialização.
- [ ] `fazer` 80 min · API que serve o pipeline do Projeto 1: `POST /predict` com as features em JSON, modelo carregado uma vez no `lifespan`.
- [ ] `fazer` 50 min · Testar com `curl` e com `/docs`, incluindo uma entrada inválida (ver o 422).
- [ ] `saber` 10 min · Por que não carregar o modelo dentro do `/predict`?
- [ ] `commit` · Código enviado.

### Ter 02/02 · 19h–21h30 · Projeto 2 em produção
- [ ] `fazer` 40 min · Reorganizar o Projeto 2 em `src/` (config num arquivo, `logging` no lugar de `print`).
- [ ] `fazer` 90 min · `POST /predict` recebendo uma imagem (UploadFile) e devolvendo as caixas ou a classe em JSON; `GET /health`.
- [ ] `commit` · Projeto 2 enviado.

### Qua 03/02 · 8h–11h30 · Docker
- [ ] `estudar` 70 min · Docker *Get started*: imagem, container, Dockerfile, build, run, portas.
- [ ] `fazer` 80 min · Dockerfile da API do Projeto 2 com `python:3.12-slim`, PyTorch CPU (ou só onnxruntime) e `.dockerignore`.
- [ ] `fazer` 40 min · `docker build` e `docker run -p 8000:8000`. Testar `/docs`. Anotar o tamanho da imagem.
- [ ] `saber` 10 min · Diferença entre imagem e container.
- [ ] `commit` · Dockerfile enviado.

### Qua 03/02 · 19h–21h30 · ONNX e latência
- [ ] `fazer` 50 min · Exportar o modelo para ONNX (doc da Ultralytics ou `torch.onnx.export`).
- [ ] `fazer` 70 min · Script que mede 100 previsões em CPU com PyTorch e com onnxruntime: média e p95 em ms.
- [ ] `fazer` 20 min · Tabela de latência no README.
- [ ] `commit` · Diário.

### Qui 04/02 · 8h–11h30 · Testes
- [ ] `estudar` 40 min · pytest *Get started* e o `TestClient` do FastAPI.
- [ ] `fazer` 100 min · 3 testes: pré-processamento (shape e normalização), `GET /health` e `POST /predict` com uma imagem de exemplo.
- [ ] `fazer` 40 min · Configurar Ruff (e, se quiser, pre-commit). Corrigir o que ele apontar.
- [ ] `saber` 10 min · O que o Pydantic valida e o que acontece quando falha?
- [ ] `commit` · Testes enviados.

### Qui 04/02 · 19h–21h30 · Demo no Spaces
- [ ] `estudar` 30 min · Quickstart do Gradio e guia do Hugging Face Spaces.
- [ ] `fazer` 90 min · `app.py` em Gradio: sobe imagem → mostra a previsão desenhada. Publicar no Spaces (pesos baixados do Hub).
- [ ] `fazer` 10 min · Mandar o link para alguém testar.
- [ ] `commit` · Diário.

### Sex 05/02 · 8h–12h · README e Carnaval
- [ ] `fazer` 90 min · README do Projeto 2: GIF da demo no topo, diagrama da arquitetura (cliente → API → modelo), latência, testes, como rodar com Docker em um comando.
- [ ] `sozinho` 30 min · Autoteste sem consultar.
- [ ] `fazer` 30 min · Decidir o Carnaval: opção A ou B da semana 9.
- [ ] `fazer` 30 min · Retrospectiva, diário, check-in.
- [ ] `commit` · Markdown da semana enviado.

## Entrega da semana

- [ ] Projeto 2 no ar: FastAPI + Docker, demo no Spaces, 3 testes e latência medida.

Pronta quando:
- [ ] `docker run -p 8000:8000 ...` sobe a API numa máquina limpa e `/docs` funciona
- [ ] `pytest` passa com os 3 testes
- [ ] O link do Spaces abre e aceita uma imagem enviada por outra pessoa
- [ ] O README tem um GIF ou uma imagem da demo no topo

Link da entrega:

## Dicas que não estão no plano

- **Carregue o modelo no `lifespan`** (o substituto do antigo `@app.on_event("startup")`).
- **Imagem Docker de ML fica gigante.** Instale o PyTorch versão CPU (`--index-url https://download.pytorch.org/whl/cpu`) ou sirva só com `onnxruntime`. A imagem pode cair de vários GB para poucas centenas de MB.
- **`.dockerignore`** com dados, venv e notebooks. Acelera o build e evita vazar arquivo.
- **Spaces grátis roda em CPU e "dorme" sem uso.** Avise no README que a primeira chamada pode demorar.
- **Ruff + pre-commit** (formatação e lint automáticos a cada commit) deixam o repositório com cara de profissional e levam 10 minutos para configurar.
- **Carnaval na semana que vem:** 08 e 09/02 são segunda e terça de Carnaval. Leia a nota no topo da semana 9 e decida até sexta.

## Autoteste

Responda sem consultar nada. Se travar, volte ao tópico. No fim, copie as perguntas para o Anki.

**1. Por que não carregar o modelo dentro do /predict?**

> Minha resposta:

**2. Imagem vs container no Docker?**

> Minha resposta:

**3. O que o Pydantic valida e o que acontece se falhar?**

> Minha resposta:

**4. Como rodar seu projeto em outra máquina com um comando?**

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
Check-in semana 08
Horas: __ de 25
Entrega: feita / parcial / não feita — link:
Autoteste: __ de 4 sem consultar
Travei em:
Quero mudar:
```
