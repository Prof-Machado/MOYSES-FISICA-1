# **PROBLEMA 3.11 · O RESULTADO DE GALILEU**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 3, Problema 11.

## Enunciado

Prove a propriedade de simetria descoberta por Galileu: ao fixar a velocidade inicial $v_0$ de um projétil, dois ângulos de lançamento simétricos em torno de $45^\circ$, isto é, $\theta = 45^\circ + \delta$ e $\theta = 45^\circ - \delta$, produzem exatamente o mesmo alcance $A$, desde que esse alcance não supere o valor máximo possível $A_m = v_0^2/g$. Obtenha a expressão de $\delta$ em termos de $v_0$ e $A$.

## Solução

Alcance no plano: $A = \dfrac{v_0^2}{g}\sin2\theta = A_m\sin2\theta$.

Com $\theta = 45^\circ \pm \delta$: $\ \sin(90^\circ \pm 2\delta) = \cos 2\delta$, igual nos dois casos. Logo

$$A = A_m\cos2\delta \ \ \blacksquare\qquad(\text{possível só se } A \le A_m)$$

$$\delta = \frac12\arccos\frac{A}{A_m} = \frac12\arccos\frac{gA}{v_0^2}$$

## Resultado

![Resultado](resultado.png)

```text
A = 20.41 m: delta = 30.00 graus -> alcances 20.41 e 20.41 m
A = 36.73 m: delta = 12.92 graus -> alcances 36.73 e 36.73 m
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
