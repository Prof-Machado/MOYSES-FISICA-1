# **PROBLEMA 11.15 · IMPULSO NUMA ARMAÇÃO QUADRADA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 11, Problema 15.

## Enunciado

Quatro discos idênticos, cada um de massa $m$, ficam posicionados nos vértices de uma armação quadrada rígida, cujas quatro barras possuem comprimento $l$ e massa que pode ser ignorada. Apoiado horizontalmente sobre uma mesa de ar, esse conjunto desliza praticamente sem atrito. Em um dos discos aplica-se, de forma instantânea, um impulso $\mathbf P$ dirigido perpendicularmente à diagonal do quadrado que passa por esse disco (ou seja, ao longo da outra diagonal). Descreva por completo o movimento do sistema após esse impulso.

## Solução

**Translação.** O CM (centro do quadrado) passa a mover-se com velocidade constante

$$\mathbf V = \frac{\mathbf P}{4m}$$

**Rotação.** O impulso é aplicado a uma distância $l/\sqrt2$ do centro, perpendicular ao raio: momento angular $L = Pl/\sqrt2$. Momento de inércia: $I = 4m(l/\sqrt2)^2 = 2ml^2$.

$$\omega = \frac{L}{I} = \frac{P}{2\sqrt2\,ml}$$

O quadrado gira uniformemente em torno do centro enquanto este avança em linha reta.

## Resultado

![Resultado](resultado.png)

```text
V = 0.250; omega = 0.3536 = P/(2 sqrt2 m l) = 0.3536
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
