# **PROBLEMA 12.19 · O PIÃO CÔNICO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 12, Problema 19.

## Enunciado

Considere um pião em forma de cone maciço e homogêneo, com massa $M$, raio de base $R$ e altura $h$. (a) Localize seu centro de massa. (b) Usando o momento de inércia do cone obtido no problema 5, obtenha a velocidade de precessão regular $\Omega$ para esse pião girando rapidamente com velocidade angular $\omega$ em torno do próprio eixo, apoiado pela ponta no solo. (c) Supondo que, durante a precessão, o eixo do pião mantenha uma inclinação $\theta$ com a vertical, determine a força horizontal $F$ que o apoio exerce sobre ele. (d) Obtenha valores numéricos de $\Omega$ e $F$ para $M = 300$ g, $R = 4$ cm, $h = 12$ cm.

## Solução

**(a)** Discos de massa $\propto z^2$ à distância $z$ do vértice:

$$z_{CM} = \frac{\int_0^h z\cdot z^2dz}{\int_0^h z^2dz} = \frac{3}{4}h\ \text{(sobre o eixo, a partir do vértice)}$$

**(b)** Rotação rápida: $\Omega = \dfrac{Mg\,z_{CM}\sin\theta}{I\omega\sin\theta}$ com $I = \tfrac{3}{10}MR^2$:

$$\Omega = \frac{\frac{3}{4}Mgh}{\frac{3}{10}MR^2\omega} = \frac{5gh}{2\omega R^2}$$

**(c)** O CM descreve um círculo de raio $\tfrac{3}{4}h\sin\theta$; a força horizontal no apoio é a centrípeta:

$$\lvert\mathbf F\rvert = \tfrac{3}{4}M\Omega^2h\sin\theta$$

**(d)** O enunciado não fornece $\omega$ nem $\theta$, necessários para números finais (note que $\Omega$ independe de $M$, pois ele se cancela, e $F$ depende de $\theta$). Para ilustrar, adotam-se $\omega = 300$ rad/s e $\theta = 30^\circ$:

$$\Omega = \frac{5\times9{,}8\times0{,}12}{2\times300\times0{,}04^2} = 6{,}1\ \text{rad/s},\qquad \lvert\mathbf F\rvert = 0{,}51\ \text{N}$$

## Resultado

![Resultado](resultado.png)

```text
(a) z_cm/h = 0.7500; (d) Omega = 6.12 rad/s; F = 0.506 N
```

## Dossiê completo (LaTeX)

- [solucao.pdf](SOLUÇÃO/solucao.pdf)
- [solucao.tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
