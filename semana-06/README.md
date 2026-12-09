# Semana 06 — Redes neurais e PyTorch

**Início:** 18/01/2027 · **Meta:** 25 h · **Bloco:** Deep learning e visão (1 de 3)

**Objetivo:** entender o backpropagation construindo uma rede do zero e escrever um loop de treino completo em PyTorch sem consultar.

## Tópicos

- [ ] Neurônio e camadas: produto escalar + viés + ativação; MLP = camadas empilhadas (T3 · P3)
- [ ] Ativações: ReLU, sigmoide, softmax; sem ativação a rede vira regressão linear (T2 · P2)
- [ ] Backpropagation: regra da cadeia no grafo de operações (T3 · P3)
- [ ] Perdas: MSE para regressão, cross-entropy para classificação (T2 · P2)
- [ ] Otimizadores: SGD, momentum, Adam; learning rate e batch size (T2 · P2)
- [ ] Tensores e autograd: `torch.tensor`, `.to(device)`, `requires_grad`, `.backward()` (T2 · P2)
- [ ] Loop de treino: Dataset, DataLoader, train/eval, zero_grad → forward → loss → backward → step (T2 · P3)
- [ ] Regularização: dropout, weight decay, early stopping, batch norm (T2 · P2)

## Onde estudar

- **Ver:** 3Blue1Brown, série *Neural Networks*, caps. 1 a 4.
- **Ver e fazer:** Karpathy, *Neural Networks: Zero to Hero*, vídeo 1 (micrograd, ~2h30). Pause e escreva cada linha junto.
- **Fazer:** tutorial oficial do PyTorch "Learn the Basics".
- **Fazer:** learnpytorch.io (Daniel Bourke), caps. 00 a 02.
- **Extra:** Andrew Ng, curso 2, semanas 1 a 3, ou Karpathy vídeo 2 (makemore).
- **Extra:** *TensorFlow Playground* (playground.tensorflow.org), para ver uma rede aprendendo ao vivo.

## Roteiro dia a dia

| Dia | Sessão | O que fazer | Feito |
| --- | --- | --- | --- |
| Seg 18/01 | 19h–22h | Revisar a semana 5. 3Blue1Brown Neural Networks caps. 1 a 4. Responder no papel o autoteste 3 (grafo de a*b + c). | [ ] |
| Ter 19/01 | 8h–11h30 | Karpathy micrograd, primeira metade: classe `Value`, grafo e backward manual. Digitando junto. | [ ] |
| Ter 19/01 | 19h–21h30 | Karpathy micrograd, segunda metade: backward automático, neurônio, MLP e loop de treino. | [ ] |
| Qua 20/01 | 8h–11h30 | **Reescrever o micrograd do zero sem o vídeo.** Onde travar, anote e só depois consulte. Conferir os gradientes contra o PyTorch. | [ ] |
| Qua 20/01 | 19h–21h30 | PyTorch "Learn the Basics" + learnpytorch.io 00 (tensores). | [ ] |
| Qui 21/01 | 8h–11h30 | learnpytorch.io 01 e 02 (workflow e classificação). Escrever o loop de treino 2 vezes de memória. | [ ] |
| Qui 21/01 | 19h–21h30 | MLP no Fashion-MNIST: curvas de treino e validação. Começar a tabela de experimentos (learning rate, camadas, dropout). | [ ] |
| Sex 22/01 | 8h–12h | Terminar os experimentos (pelo menos 6 linhas na tabela). README. Autoteste e check-in. | [ ] |

## Entrega da semana

- [ ] Seu micrograd + MLP no Fashion-MNIST com tabela de experimentos.

Pronta quando:
- [ ] O micrograd tem um teste que compara os gradientes dele com os do PyTorch
- [ ] O notebook do Fashion-MNIST mostra as curvas de loss de treino e de validação
- [ ] A tabela tem pelo menos 6 experimentos, com uma conclusão escrita sobre o que mais ajudou

Link da entrega:

## Dicas que não estão no plano

- **GPU grátis:** Fashion-MNIST roda bem em CPU, mas já teste o Kaggle Notebooks (cerca de 30 h de GPU por semana) e o Google Colab. Na semana 7 você vai precisar.
- **Fixe as sementes** (`torch.manual_seed`, `np.random.seed`) desde já. Sem isso a tabela de experimentos não é comparável.
- **Overfit de propósito primeiro:** treine com 1 batch até a loss chegar perto de zero. Se não chegar, o bug está no código, não nos hiperparâmetros. É a dica nº 1 do "A Recipe for Training Neural Networks" (Karpathy, blog). Leia esse post.
- **Device em uma linha:** `device = "cuda" if torch.cuda.is_available() else "cpu"` (no Mac com chip M, `"mps"`).

## Autoteste

Responda sem consultar nada. Se travar, volte ao tópico. No fim, copie as perguntas para o Anki.

**1. O que acontece se esquecer zero_grad()?**

> Minha resposta:

**2. Por que model.eval() e no_grad() na validação?**

> Minha resposta:

**3. Derivadas à mão de y = a*b + c?**

> Minha resposta:

**4. Loss de treino cai e de validação sobe: e agora?**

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
Check-in semana 06
Horas: __ de 25
Entrega: feita / parcial / não feita — link:
Autoteste: __ de 4 sem consultar
Travei em:
Quero mudar:
```
