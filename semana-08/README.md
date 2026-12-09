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

## Roteiro dia a dia

| Dia | Sessão | O que fazer | Feito |
| --- | --- | --- | --- |
| Seg 01/02 | 19h–22h | Revisar a semana 7. Instalar o Docker. FastAPI tutorial: first steps, path e query params, request body. | [ ] |
| Ter 02/02 | 8h–11h30 | FastAPI: Pydantic, "Request Files", `lifespan` para carregar o modelo. API "hello world" e depois uma API que serve o modelo do Projeto 1. | [ ] |
| Ter 02/02 | 19h–21h30 | Projeto 2: reorganizar em `src/` (config, logging). Rota `/predict` com upload de imagem e `/health`. | [ ] |
| Qua 03/02 | 8h–11h30 | Docker *Get started*. Dockerfile da API, build e run. Testar com curl e com `/docs`. | [ ] |
| Qua 03/02 | 19h–21h30 | Exportar para ONNX e medir a latência em CPU (média e p95 de 100 chamadas), comparando PyTorch e ONNX. | [ ] |
| Qui 04/02 | 8h–11h30 | pytest: 3 testes (pré-processamento, `/health`, `/predict` com imagem de exemplo) usando o `TestClient`. | [ ] |
| Qui 04/02 | 19h–21h30 | Demo no Gradio + publicação no Hugging Face Spaces. | [ ] |
| Sex 05/02 | 8h–12h | README com diagrama da arquitetura e a latência. Autoteste e check-in. | [ ] |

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
