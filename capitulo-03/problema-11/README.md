# **PROBLEMA 3.11 · O RESULTADO DE GALILEU**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 3, Problema 11.

## Enunciado

Demonstre o resultado de Galileu (pág. 53 do livro): para uma dada velocidade inicial $v_0$, um projétil atinge o mesmo alcance $A$ com dois ângulos de elevação, $\theta = 45^\circ + \delta$ e $\theta = 45^\circ - \delta$, desde que $A$ não ultrapasse o alcance máximo $A_m = v_0^2/g$. Calcule $\delta$ em função de $v_0$ e $A$.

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

## Como rodar

```bash
python solucao.py
```
