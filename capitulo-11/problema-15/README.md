# **PROBLEMA 11.15 · IMPULSO NUMA ARMAÇÃO QUADRADA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 11, Problema 15. Enunciado em paráfrase fiel.

## Enunciado

Quatro discos iguais de massa $m$ ocupam os vértices de uma armação quadrada de quatro barras rígidas de comprimento $l$ e massa desprezível, sobre uma mesa de ar horizontal sem atrito. Transmite-se um impulso instantâneo $\mathbf P$ a uma das massas, na direção de uma das diagonais do quadrado (perpendicular à diagonal que passa por essa massa; figura). Descreva completamente o movimento subsequente.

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

## Como rodar

```bash
python solucao.py
```
