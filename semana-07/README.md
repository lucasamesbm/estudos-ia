# Semana 07 — Visão computacional

**Início:** 25/01/2027 · **Meta:** 25 h · **Bloco:** Deep learning e visão (2 de 3)

**Objetivo:** treinar classificadores e detectores com transfer learning e saber avaliá-los. É a semana que mais conversa com o seu estágio.

## Tópicos

- [ ] Imagem como tensor: canais, (C, H, W) vs (H, W, C), normalização, OpenCV (BGR) vs PIL (RGB) (T2 · P2)
- [ ] Convolução: filtro, stride, padding, pooling; por que usa menos parâmetros que a MLP (T3 · P2)
- [ ] Arquiteturas: ResNet (conexão residual), EfficientNet, ViT (T2 · P1)
- [ ] Transfer learning: congelar o backbone, trocar a cabeça, fine-tuning; torchvision e timm (T2 · P3)
- [ ] Data augmentation: flip, crop, cor, mosaic; o que não fazer (T2 · P2)
- [ ] Detecção: bounding box, IoU, NMS, anchors; YOLO na prática (T2 · P2)
- [ ] Métricas: precisão e recall por classe, mAP@0.5 e mAP@0.5:0.95 (T2 · P2)
- [ ] Segmentação: semântica vs instância; U-Net e Mask R-CNN na ideia (T1 · P1)
- [ ] Dados: anotar no Roboflow ou CVAT, formatos YOLO e COCO, desbalanceamento (T1 · P2)

## Onde estudar

- **Ver e fazer:** fast.ai, *Practical Deep Learning for Coders*, lições 1 a 3.
- **Ler:** Stanford CS231n, notas sobre CNNs e transfer learning.
- **Fazer:** tutorial oficial do PyTorch de transfer learning.
- **Fazer:** learnpytorch.io, caps. 03 a 06.
- **Consultar:** documentação da Ultralytics (train, val, predict, export).
- **Extra:** Roboflow Universe, datasets prontos e anotados.
- **Extra:** *CNN Explainer* (poloclub.github.io/cnn-explainer), visualização interativa de convolução.

## Passo a passo diário

Cada sessão é uma lista para seguir de cima para baixo. Tipos de tarefa: `estudar` (ler ou assistir com anotações), `fazer` (exercício, pode consultar), `sozinho` (refazer sem consultar nada: é a prova de que aprendeu), `saber` (responder em voz alta, sem olhar) e `commit` (salvar no GitHub). Os minutos são uma estimativa: se estourar, siga a ordem de corte do `COMO-ESTUDAR.md`.

### Seg 25/01 · 19h–22h · Dataset do Projeto 2
- [ ] `sozinho` 15 min · Autoteste da semana 6.
- [ ] `fazer` 60 min · Escolher o dataset do Projeto 2 (ver `PROJETOS.md`). Conferir a licença e baixar no formato YOLO ou de pastas por classe.
- [ ] `fazer` 60 min · Olhar 50 imagens e as anotações. Contar exemplos por classe e anotar problemas (classe rara, anotação errada, imagens repetidas).
- [ ] `fazer` 30 min · Testar a GPU no Kaggle Notebooks (telefone verificado) ou no Colab.
- [ ] `commit` · Diário com a escolha e o porquê.

### Ter 26/01 · 8h–11h30 · Convolução
- [ ] `estudar` 70 min · Notas do CS231n sobre redes convolucionais: camada convolucional, stride, padding, pooling, contagem de parâmetros.
- [ ] `estudar` 20 min · *CNN Explainer*: seguir uma imagem pela rede.
- [ ] `fazer` 80 min · Convolução 2D em NumPy (laços sobre a imagem) + filtro de borda Sobel numa foto sua em escala de cinza. Mostrar antes e depois.
- [ ] `fazer` 20 min · Carregar uma imagem com OpenCV e com PIL e mostrar a diferença BGR vs RGB e HWC vs CHW.
- [ ] `saber` 10 min · Por que uma CNN tem menos parâmetros que uma MLP na mesma imagem?
- [ ] `commit` · Notebook enviado.

### Ter 26/01 · 19h–21h30 · CNN do zero no CIFAR-10
- [ ] `fazer` 120 min · learnpytorch.io 03: CNN pequena (estilo TinyVGG) no CIFAR-10 na GPU. Anotar a acurácia de validação.
- [ ] `fazer` 20 min · Mostrar 9 previsões erradas com a classe certa e a prevista.
- [ ] `commit` · Diário.

### Qua 27/01 · 8h–11h30 · Transfer learning
- [ ] `estudar` 60 min · fast.ai lição 1 (assistir) e tutorial "Transfer Learning for Computer Vision" do PyTorch.
- [ ] `fazer` 90 min · ResNet18 pré-treinada no CIFAR-10: primeiro só a cabeça (backbone congelado), depois fine-tuning do modelo todo com learning rate menor.
- [ ] `fazer` 20 min · Tabela: CNN do zero vs ResNet congelada vs fine-tuning.
- [ ] `saber` 10 min · Por que transfer learning funciona com poucos dados?
- [ ] `commit` · Notebook enviado.

### Qua 27/01 · 19h–21h30 · Projeto 2: baseline
- [ ] `fazer` 30 min · Repositório do Projeto 2 criado; split treino/val/teste fixo e documentado (atenção a imagens quase iguais em splits diferentes).
- [ ] `fazer` 90 min · Baseline: YOLO pequeno com configuração padrão (detecção) ou ResNet18 com fine-tuning (classificação). Rodar na GPU.
- [ ] `fazer` 20 min · Anotar a métrica do baseline no README.
- [ ] `commit` · Projeto 2 enviado.

### Qui 28/01 · 8h–11h30 · Detecção e métricas
- [ ] `estudar` 50 min · IoU, NMS, anchors e como o YOLO prevê caixas. Documentação da Ultralytics: modos train, val e predict.
- [ ] `fazer` 50 min · Função `iou(box_a, box_b)` em NumPy com 3 testes (iguais, sem sobreposição, parcial).
- [ ] `estudar` 40 min · Precisão, recall e mAP@0.5 e @0.5:0.95: o que cada um mede.
- [ ] `estudar` 40 min · fast.ai lição 2 por cima (data augmentation e limpeza de dados).
- [ ] `saber` 10 min · O que significa mAP@0.5 alto e mAP@0.5:0.95 baixo?
- [ ] `commit` · Notebook enviado.

### Qui 28/01 · 19h–21h30 · Projeto 2: experimentos
- [ ] `fazer` 100 min · 2 ou 3 experimentos, mudando uma coisa por vez: augmentation, tamanho do modelo, resolução da imagem, épocas.
- [ ] `fazer` 30 min · Métrica por classe e matriz de confusão do melhor modelo.
- [ ] `commit` · Tabela de experimentos no README.

### Sex 29/01 · 8h–12h · Análise de erros e fechamento
- [ ] `fazer` 90 min · Separar 10 erros: imagem, o que o modelo previu, o tipo de erro (falso positivo, classe confundida, objeto pequeno, anotação errada) e uma hipótese.
- [ ] `fazer` 30 min · Subir os pesos do melhor modelo para o Hugging Face Hub ou numa release do GitHub (fora do Git).
- [ ] `fazer` 30 min · README parte 1 do Projeto 2.
- [ ] `sozinho` 30 min · Autoteste sem consultar.
- [ ] `fazer` 30 min · Retrospectiva, diário, check-in.
- [ ] `commit` · Markdown da semana enviado.

## Entrega da semana

- [ ] Projeto 2 (parte 1): modelo treinado, mAP ou F1 por classe e 10 erros analisados.

Pronta quando:
- [ ] A métrica por classe está numa tabela, junto com o baseline
- [ ] Os 10 erros estão com imagem e um tipo de erro atribuído (falso positivo, classe confundida, objeto pequeno, anotação errada...)
- [ ] Os pesos do melhor modelo estão salvos **fora do Git** (Hugging Face Hub ou release do GitHub)

Link da entrega:

## Dicas que não estão no plano

- **Licença da Ultralytics:** o YOLO da Ultralytics é **AGPL-3.0**. Para portfólio aberto não tem problema, mas saiba explicar isso numa entrevista: em empresa, usar AGPL em produto fechado exige licença comercial. Alternativas com licença permissiva: torchvision (Faster R-CNN, RetinaNet), RT-DETR em outras implementações, YOLOX (Apache-2.0).
- **Licença do dataset:** confira no Roboflow Universe ou no Kaggle se a licença permite uso público e cite no README.
- **Seu estágio é um trunfo, mas com limite:** use a *experiência* (o que funcionou, armadilhas de anotação) e nunca dados, pesos ou código da empresa. Combine com seu gestor o que pode ser citado no currículo.
- **Veja as predições, não só o mAP.** O `results.png` e as imagens de val da Ultralytics mostram o que a métrica esconde.
- **Erro de anotação é comum em dataset público.** Se uma parte dos "erros" do modelo for anotação errada, isso é um ótimo achado para o README.

## Autoteste

Responda sem consultar nada. Se travar, volte ao tópico. No fim, copie as perguntas para o Anki.

**1. Por que transfer learning funciona com poucos dados?**

> Minha resposta:

**2. O que é IoU e para que serve o NMS?**

> Minha resposta:

**3. mAP@0.5 alto e mAP@0.5:0.95 baixo significa o quê?**

> Minha resposta:

**4. Uma classe erra muito: o que investigar primeiro?**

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
Check-in semana 07
Horas: __ de 25
Entrega: feita / parcial / não feita — link:
Autoteste: __ de 4 sem consultar
Travei em:
Quero mudar:
```
