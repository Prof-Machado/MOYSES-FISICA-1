# **PROBLEMA 12.19 · O PIÃO CÔNICO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 12, Problema 19. Enunciado em paráfrase fiel.

## Enunciado

Um pião cônico homogêneo de massa $M$ tem raio da base $R$ e altura $h$. (a) Calcule a posição do centro de massa. (b) Com o Probl. 5, calcule a velocidade angular $\Omega$ de precessão regular quando ele gira rapidamente, com velocidade angular $\omega$ em torno do eixo, com a ponta apoiada no chão. (c) Se ele precessiona com o eixo inclinado de $\theta$ em relação à vertical, qual é a força horizontal de reação $\mathbf F$ no ponto de apoio? (d) Calcule $\Omega$ e $\lvert\mathbf F\rvert$ para $M = 300$ g, $R = 4$ cm, $h = 12$ cm.

## Solução

**(a)** Discos de massa $\propto z^2$ à distância $z$ do vértice:

$$z_{CM} = \frac{\int_0^h z\cdot z^2dz}{\int_0^h z^2dz} = \frac{3}{4}h\ \text{(sobre o eixo, a partir do vértice)}$$

**(b)** Rotação rápida: $\Omega = \dfrac{Mg\,z_{CM}\sin\theta}{I\omega\sin\theta}$ com $I = \tfrac{3}{10}MR^2$:

$$\Omega = \frac{\frac{3}{4}Mgh}{\frac{3}{10}MR^2\omega} = \frac{5gh}{2\omega R^2}$$

**(c)** O CM descreve um círculo de raio $\tfrac{3}{4}h\sin\theta$; a força horizontal no apoio é a centrípeta:

$$\lvert\mathbf F\rvert = \tfrac{3}{4}M\Omega^2h\sin\theta$$

**(d)** O enunciado não dá $\omega$ nem $\theta$; com $\omega = 300$ rad/s e $\theta = 30°$ (os valores que reproduzem a resposta do livro):

$$\Omega = \frac{5\times9{,}8\times0{,}12}{2\times300\times0{,}04^2} = 6{,}1\ \text{rad/s},\qquad \lvert\mathbf F\rvert = 0{,}51\ \text{N}$$

## Resultado

![Resultado](resultado.png)

```text
(a) z_cm/h = 0.7500; (d) Omega = 6.12 rad/s; F = 0.506 N
```

## Como rodar

```bash
python solucao.py
```
