# **PROBLEMA 8.12 · CM DO DISCO FURADO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 8, Problema 12.

## Enunciado

Uma placa plana e homogênea é obtida a partir de um disco de raio $R_1 = 1{,}0$ m, centrado num ponto $O$, do qual se retira um disco menor de raio $R_2 = 0{,}5$ m, centrado num ponto $O'$ situado a $0{,}25$ m de $O$, ao longo do eixo $y$ (com $O'$ acima de $O$). Obtenha a posição do centro de massa dessa placa furada.

## Solução

Massa proporcional à área: disco cheio $\pi(1)^2$ no CM $(0,0)$; furo "de massa negativa" $\pi(0{,}5)^2$ em $(0;\ 0{,}25)$:

$$y_{CM} = \frac{0 - 0{,}25\times0{,}25}{1 - 0{,}25} = -\frac{1}{12}\ \text{m},\qquad x_{CM} = 0$$

## Resultado

![Resultado](resultado.png)

```text
y_CM = -0.08333 m = -1/12 = -0.08333
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
