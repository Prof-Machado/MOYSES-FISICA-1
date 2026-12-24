# **PROBLEMA 8.7 · O GAFANHOTO NA FOLHA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 8, Problema 7.

## Enunciado

Um gafanhoto pousado na beirada superior de uma folha de papel que boia na água de um tanque salta, com velocidade inicial de 4 m/s, em direção à beirada inferior, no sentido do comprimento. A massa do gafanhoto é 1 g, a da folha 4 g, e o comprimento da folha é 30 cm. Para que valores do ângulo $\theta$ entre a direção do salto e a horizontal o gafanhoto volta a cair sobre a folha?

## Solução

Momento horizontal (sem atrito com a água): $\ m v\cos\theta = M V \Rightarrow V = \tfrac{1}{4}v\cos\theta$, no sentido oposto.

Tempo de voo $T = 2v\sin\theta/g$. Deslocamento do gafanhoto **em relação à folha**:

$$\Delta x = (v\cos\theta + V)\,T = \frac{5}{4}\,\frac{v^2\sin2\theta}{g}$$

Cai sobre a folha se $\Delta x \le 0{,}30$ m:

$$\sin2\theta \le \frac{4\times0{,}30\times9{,}8}{5\times16} = 0{,}147 \Rightarrow \theta \le 4{,}23°\ \ \text{ou}\ \ \theta \ge 85{,}77°$$

## Resultado

![Resultado](resultado.png)

```text
theta < 4.23 ou theta > 85.77 graus
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```
