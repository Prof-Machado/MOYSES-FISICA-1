# **PROBLEMA 13.3 · A BOLA NO CAMINHÃO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 13, Problema 3. Enunciado em paráfrase fiel.

## Enunciado

Na traseira de um caminhão aberto que acelera uniformemente a 3 m/s² numa estrada horizontal, um estudante quer lançar uma bola para o ar de modo que ela volte às suas mãos sem que ele saia do lugar. Em que ângulo com a vertical a bola deve ser lançada?

## Solução

No referencial do caminhão a bola sente a gravidade efetiva $\mathbf g_{ef} = \mathbf g - \mathbf A$: para baixo e para trás. Num campo uniforme, a bola volta ao ponto de partida só se for lançada ao longo de $-\mathbf g_{ef}$, para cima e **para a frente**:

$$\tan\theta = \frac{A}{g} = \frac{3}{9{,}8} \Rightarrow \theta \approx 17°$$

## Resultado

![Resultado](resultado.png)

```text
theta = 17.0 graus; retorno: x = 8.88e-16, y = 1.78e-15
```

## Como rodar

```bash
python solucao.py
```
