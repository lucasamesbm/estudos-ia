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

## Passo a passo diário

Cada sessão é uma lista para seguir de cima para baixo. Tipos de tarefa: `estudar` (ler ou assistir com anotações), `fazer` (exercício, pode consultar), `sozinho` (refazer sem consultar nada: é a prova de que aprendeu), `saber` (responder em voz alta, sem olhar) e `commit` (salvar no GitHub). Os minutos são uma estimativa: se estourar, siga a ordem de corte do `COMO-ESTUDAR.md`.

### Seg 18/01 · 19h–22h · Intuição de redes neurais
- [ ] `sozinho` 15 min · Autoteste da semana 5.
- [ ] `estudar` 70 min · 3Blue1Brown *Neural Networks*, caps. 1 a 4 (o que é uma rede, gradiente descendente, backprop intuitivo e com cálculo).
- [ ] `fazer` 40 min · No papel: desenhar o grafo de `y = a*b + c` com a=2, b=-3, c=10 e calcular ∂y/∂a, ∂y/∂b, ∂y/∂c.
- [ ] `fazer` 30 min · Brincar no *TensorFlow Playground*: resolver o dataset em espiral mudando camadas e ativação.
- [ ] `saber` 10 min · Por que, sem ativação, uma rede de várias camadas vira uma regressão linear?
- [ ] `commit` · Diário.

### Ter 19/01 · 8h–11h30 · micrograd, primeira metade
- [ ] `estudar` 30 min · Antes do vídeo: rever a regra da cadeia (semana 3).
- [ ] `fazer` 150 min · Karpathy, *Zero to Hero* vídeo 1, até o backward automático da classe `Value`. Digitar junto, pausando a cada trecho. Anotar cada "aha".
- [ ] `saber` 10 min · O que é o `_backward` de uma soma? E de uma multiplicação?
- [ ] `commit` · Notebook enviado.

### Ter 19/01 · 19h–21h30 · micrograd, segunda metade
- [ ] `fazer` 100 min · Resto do vídeo: `tanh`, ordenação topológica, `Neuron`, `Layer`, `MLP` e o loop de treino.
- [ ] `fazer` 30 min · Treinar o MLP do micrograd num dataset pequeno e plotar a loss.
- [ ] `commit` · Diário.

### Qua 20/01 · 8h–11h30 · Reescrever o micrograd sozinho
- [ ] `sozinho` 120 min · Num arquivo novo `micrograd/engine.py`, reescrever `Value` com `+`, `*`, `tanh` e `backward()` **sem o vídeo**. Onde travar, anotar e só então consultar.
- [ ] `fazer` 40 min · Teste com pytest: os gradientes do seu `Value` batem com os do PyTorch (`requires_grad=True`) numa expressão.
- [ ] `fazer` 40 min · Reescrever `Neuron`/`Layer`/`MLP` em `micrograd/nn.py`.
- [ ] `commit` · micrograd enviado.

### Qua 20/01 · 19h–21h30 · PyTorch básico
- [ ] `fazer` 80 min · Tutorial oficial "Learn the Basics": tensores, datasets e dataloaders, transforms, construir o modelo.
- [ ] `fazer` 50 min · learnpytorch.io 00 (fundamentos de tensores), digitando os exemplos.
- [ ] `saber` 10 min · O que `requires_grad` faz? O que é `.to(device)`?
- [ ] `commit` · Diário.

### Qui 21/01 · 8h–11h30 · Loop de treino
- [ ] `fazer` 60 min · "Learn the Basics": autograd, otimização (loop de treino e de teste), salvar e carregar.
- [ ] `fazer` 70 min · learnpytorch.io 01 (workflow) e 02 (classificação).
- [ ] `sozinho` 40 min · Escrever o loop de treino de memória, duas vezes: `model.train()`, `zero_grad`, forward, loss, `backward`, `step`; validação com `model.eval()` e `torch.no_grad()`.
- [ ] `estudar` 20 min · Post "A Recipe for Training Neural Networks" (Karpathy), primeira metade.
- [ ] `saber` 10 min · O que acontece se esquecer `zero_grad()`?
- [ ] `commit` · Notebook enviado.

### Qui 21/01 · 19h–21h30 · Fashion-MNIST
- [ ] `fazer` 70 min · MLP no Fashion-MNIST (sementes fixas): curvas de loss de treino e validação, acurácia na validação.
- [ ] `fazer` 30 min · Overfit de propósito com 1 batch: a loss chega perto de zero?
- [ ] `fazer` 30 min · Começar a tabela de experimentos: learning rate, nº de camadas, dropout, acurácia.
- [ ] `commit` · Diário.

### Sex 22/01 · 8h–12h · Experimentos e fechamento
- [ ] `fazer` 90 min · Completar pelo menos 6 experimentos (inclua Adam vs SGD, dropout, weight decay, early stopping).
- [ ] `fazer` 40 min · README: micrograd + Fashion-MNIST, tabela de experimentos e uma conclusão sobre o que mais ajudou.
- [ ] `sozinho` 30 min · Autoteste sem consultar.
- [ ] `fazer` 40 min · Retrospectiva, diário, check-in.
- [ ] `commit` · Markdown da semana enviado.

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
