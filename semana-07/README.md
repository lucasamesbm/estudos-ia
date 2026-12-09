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

## Roteiro dia a dia

| Dia | Sessão | O que fazer | Feito |
| --- | --- | --- | --- |
| Seg 25/01 | 19h–22h | Revisar a semana 6. Escolher o dataset do Projeto 2 (ver `PROJETOS.md`): baixar, olhar 50 imagens e as anotações, contar exemplos por classe. | [ ] |
| Ter 26/01 | 8h–11h30 | Notas do CS231n sobre CNNs. Convolução 2D em NumPy + filtro de borda (Sobel) numa foto sua. | [ ] |
| Ter 26/01 | 19h–21h30 | learnpytorch.io 03: CNN simples do zero no CIFAR-10 (GPU no Kaggle ou Colab). | [ ] |
| Qua 27/01 | 8h–11h30 | fast.ai lição 1 + tutorial de transfer learning do PyTorch. ResNet pré-treinada no CIFAR-10 e comparação com a CNN do zero. | [ ] |
| Qua 27/01 | 19h–21h30 | Projeto 2: repositório criado, split treino/val/teste fixo, baseline treinado (YOLO pequeno ou ResNet18 com config padrão). | [ ] |
| Qui 28/01 | 8h–11h30 | IoU, NMS e mAP: implementar IoU em NumPy, ler a doc de val da Ultralytics. fast.ai lição 2 ou 3 por cima. | [ ] |
| Qui 28/01 | 19h–21h30 | Projeto 2: 2 ou 3 experimentos (augmentation, tamanho do modelo, resolução). Métrica por classe e matriz de confusão. | [ ] |
| Sex 29/01 | 8h–12h | Análise de 10 erros com imagem e explicação. README parte 1. Autoteste e check-in. | [ ] |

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
