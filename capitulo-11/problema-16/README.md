# **PROBLEMA 11.16 · O DISCO QUE GRUDA NO HALTERE**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 11, Problema 16.

## Enunciado

Um haltere é formado por dois discos iguais, numerados 1 e 2, cada um de massa $m$, conectados por uma haste rígida cuja massa se despreza e cujo comprimento vale $l=30$ cm; apoiado horizontalmente sobre uma mesa de ar, esse haltere permanece em repouso, livre de atrito apreciável. Um terceiro disco, também de massa $m$, desloca-se com velocidade $v_0=3$ m/s numa direção perpendicular ao haltere, atinge o disco 2 de frente e gruda nele, permanecendo colado após a colisão. Descreva completamente como o sistema se move depois desse choque.

## Solução

**CM:** massa $2m$ no disco 2 e $m$ no disco 1 $\Rightarrow$ CM sobre o haltere, a $l/3 = 10$ cm do disco 2. Velocidade:

$$V = \frac{mv_0}{3m} = 1\ \text{m/s},\ \text{na direção de } \mathbf v_0$$

**Rotação em torno do CM:** momento angular $\ L = mv_0\,\dfrac{l}{3} = 0{,}3\,m$ (SI). Momento de inércia:

$$I = m\left(\frac{2l}{3}\right)^2 + 2m\left(\frac{l}{3}\right)^2 = 0{,}06\,m$$

$$\omega = \frac{L}{I} = 5\ \text{rad/s}$$

O haltere avança a 1 m/s girando uniformemente a 5 rad/s em torno do ponto a 10 cm do disco 2.

## Resultado

![Resultado](resultado.png)

```text
V = 1.00 m/s; L = 0.300 m; I = 0.060 m; omega = 5.00 rad/s
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
