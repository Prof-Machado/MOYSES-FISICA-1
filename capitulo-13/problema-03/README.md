# **PROBLEMA 13.3 · A BOLA NO CAMINHÃO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 13, Problema 3.

## Enunciado

Um estudante distraído viaja de pé na parte traseira de uma caçamba aberta, que ganha velocidade de modo constante, numa taxa de 3 m/s², sobre uma pista reta e nivelada. Ele pretende arremessar uma bola para cima e recebê-la de volta sem sair do lugar onde está. Com que inclinação, tomada a partir da vertical, ele deve arremessar a bola?

## Solução

No referencial do caminhão a bola sente a gravidade efetiva $\mathbf g_{ef} = \mathbf g - \mathbf A$: para baixo e para trás. Num campo uniforme, a bola volta ao ponto de partida só se for lançada ao longo de $-\mathbf g_{ef}$, para cima e **para a frente**:

$$\tan\theta = \frac{A}{g} = \frac{3}{9{,}8} \Rightarrow \theta \approx 17°$$

## Resultado

![Resultado](resultado.png)

```text
theta = 17.0 graus; retorno: x = 8.88e-16, y = 1.78e-15
```

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```

## Dossiê completo (LaTeX)

[`SOLUÇÃO/solucao.pdf`](SOLUÇÃO/solucao.pdf) · [`SOLUÇÃO/solucao.tex`](SOLUÇÃO/solucao.tex)
