# **PROBLEMA 12.9 · A POLIA COM MASSA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 12, Problema 9. Enunciado em paráfrase fiel.

## Enunciado

Calcule o efeito da massa $M$ da polia (raio $R$) sobre o sistema do Cap. 4, Probl. 12: a massa $m$, que desliza sem atrito sobre a mesa, está ligada à massa suspensa $m'$ por um fio que passa pela polia. Determine (a) a aceleração $a$; (b) as tensões $T$ e $T'$ nos fios ligados a $m$ e a $m'$.

## Solução

Polia (disco): $\ (T' - T)R = \tfrac{1}{2}MR^2\,\dfrac{a}{R} \Rightarrow T' - T = \tfrac{1}{2}Ma$

$$T = ma,\qquad m'g - T' = m'a$$

**(a)** Somando: $\ m'g = \left(m + m' + \tfrac{M}{2}\right)a$

$$a = \frac{m'g}{m + m' + M/2}$$

**(b)** $$T = \frac{mm'g}{m + m' + M/2},\qquad T' = \frac{\left(m + \tfrac{M}{2}\right)m'g}{m + m' + M/2}$$

## Resultado

![Resultado](resultado.png)

```text
a = 2.8000 (fórmula 2.8000); T = 5.6000; T' = 7.0000 (fórmula 7.0000)
```

## Como rodar

```bash
python solucao.py
```
