# **PROBLEMA 7.19 · O ESQUIMÓ E O IGLU**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 7, Problema 19.

## Enunciado

Um menino inuit escorrega, sem querer, a partir do repouso no topo do seu iglu, um domo de gelo de formato hemisférico com $3$ m de altura (raio $r=3$ m). Determine: (a) a altura acima do solo em que ele perde contato com a superfície do domo; (b) a que distância horizontal da parede do iglu ele atinge o chão.

## Solução

$r = 3$ m. Ângulo $\varphi$ a partir do topo: $v^2 = 2gr(1 - \cos\varphi)$ e $N = mg\cos\varphi - mv^2/r$.

**(a)** $N = 0$: $\ 3\cos\varphi = 2 \Rightarrow \cos\varphi = 2/3$, altura $r\cos\varphi = 2$ m.

**(b)** Ao sair: $x_0 = r\sin\varphi = \sqrt5 = 2{,}24$ m, $v_0 = \sqrt{2gr/3} = 4{,}43$ m/s, apontando $\varphi = 48{,}2^\circ$ abaixo da horizontal:

$$v_x = 2{,}95\ \text{m/s},\qquad v_y = 3{,}30\ \text{m/s (para baixo)}$$

Queda de 2 m: $\ 2 = 3{,}30\,t + 4{,}9\,t^2 \Rightarrow t = 0{,}385$ s; $\ x = 2{,}24 + 2{,}95(0{,}385) = 3{,}37$ m.

Distância da parede (base do domo em $x = 3$ m): $\approx 0{,}37$ m.

## Resultado

![Resultado](resultado.png)

```text
(a) y0 = 2.00 m; (b) v0 = 4.43 m/s, t = 0.385 s, x = 3.374 m, d = 0.374 m
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
