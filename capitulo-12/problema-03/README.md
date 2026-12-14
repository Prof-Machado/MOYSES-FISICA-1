# **PROBLEMA 12.3 · ANEL CIRCULAR (LÂMINA)**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 12, Problema 3. Enunciado em paráfrase fiel.

## Enunciado

Calcule o momento de inércia de uma lâmina homogênea de massa $M$ em forma de anel circular, de raio interno $r_1$ e externo $r_2$: (a) em relação ao eixo perpendicular ao plano pelo centro; (b) em relação a um diâmetro. Verifique os casos limites do disco e do aro.

## Solução

**(a)** Densidade superficial $\sigma = M/\pi(r_2^2 - r_1^2)$:

$$I_z = \int_{r_1}^{r_2}\sigma\,2\pi r\,r^2\,dr = \frac{\sigma\pi}{2}(r_2^4 - r_1^4) = \tfrac{1}{2}M(r_1^2 + r_2^2)$$

**(b)** Eixos perpendiculares: $\ I_{diâm} = \tfrac{1}{2}I_z = \tfrac{1}{4}M(r_1^2 + r_2^2)$

**Limites:** disco ($r_1 = 0$): $\tfrac{1}{2}MR^2$ e $\tfrac{1}{4}MR^2$. Aro ($r_1 = r_2 = R$): $MR^2$ e $\tfrac{1}{2}MR^2$.

## Resultado

![Resultado](resultado.png)

```text
Iz/M = 0.58000; (r1²+r2²)/2 = 0.58000
```

## Como rodar

```bash
python solucao.py
```
