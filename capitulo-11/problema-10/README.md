# **PROBLEMA 11.10 · FORÇA REPULSIVA EM 1/r³**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 11, Problema 10. Enunciado em paráfrase fiel.

## Enunciado

Uma partícula de massa $m$ move-se num campo central repulsivo, com força de módulo $F(r) = mA^2/r^3$ ($A$ constante). Ela vem de muito longe com parâmetro de choque $b$ e velocidade $v_0$. (a) Escreva o potencial efetivo $V_{ef}(r)$ em função de $b$ e $v_0$. (b) Calcule a distância $r_0$ de máxima aproximação.

## Solução

$U(r) = \dfrac{mA^2}{2r^2}$ (pois $-dU/dr = mA^2/r^3$) e $l = mv_0b$.

**(a)** $$V_{ef} = \frac{mA^2}{2r^2} + \frac{mv_0^2b^2}{2r^2} = \frac{mv_0^2}{2r^2}\left(b^2 + \frac{A^2}{v_0^2}\right)$$

**(b)** $\tfrac{1}{2}mv_0^2 = V_{ef}(r_0)$:

$$r_0 = \sqrt{b^2 + \frac{A^2}{v_0^2}}$$

## Resultado

![Resultado](resultado.png)

```text
r0 = 1.0966; V_ef(r0) = 2.0000 = mv0²/2 = 2.0000
```

## Como rodar

```bash
python solucao.py
```
