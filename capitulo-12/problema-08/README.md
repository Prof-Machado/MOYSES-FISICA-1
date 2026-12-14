# **PROBLEMA 12.8 · O ALÇAPÃO QUE CAI**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 12, Problema 8. Enunciado em paráfrase fiel.

## Enunciado

Um alçapão quadrado, de lado $a$ e massa $M$, está levantado verticalmente, em equilíbrio sobre as dobradiças, quando uma ligeira trepidação o faz cair. Desprezando o atrito, que velocidade angular terá ao bater no chão?

## Solução

$I = \tfrac{1}{3}Ma^2$ em torno das dobradiças; o CM desce $a/2$:

$$Mg\frac{a}{2} = \tfrac{1}{2}\cdot\tfrac{1}{3}Ma^2\,\omega^2 \Rightarrow \omega = \sqrt{\frac{3g}{a}}$$

## Resultado

![Resultado](resultado.png)

```text
a = 0.8 m: omega = 6.062 rad/s; energia: 3.9200 = 3.9200
```

## Como rodar

```bash
python solucao.py
```
