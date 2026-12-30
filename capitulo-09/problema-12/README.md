# **PROBLEMA 9.12 · DEFLEXÃO DE 60° NO CM**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 9, Problema 12.

## Enunciado

Uma partícula com velocidade $v_0$ sofre colisão elástica com outra igual, inicialmente parada. Observado a partir do CM, o rumo do movimento muda de 60° devido ao choque. Obtenha, no referencial do laboratório, os ângulos de desvio em relação à trajetória original da partícula incidente e as velocidades resultantes das duas partículas.

## Solução

No CM ($V = v_0/2$) cada partícula tem velocidade $v_0/2$; depois do choque elas giram de 60° e mantêm o módulo.

**Incidente:** $\ \mathbf v_1 = \tfrac{v_0}{2}(1 + \cos60°,\ \sin60°)$

$$\theta_1 = 30°,\qquad v_1 = v_0\cos30° = \frac{\sqrt3}{2}v_0$$

**Alvo:** $\ \mathbf v_2 = \tfrac{v_0}{2}(1 - \cos60°,\ -\sin60°)$

$$\theta_2 = -60°,\qquad v_2 = v_0\sin30° = \frac{v_0}{2}$$

As duas saem a 90° uma da outra, como sempre para massas iguais.

## Resultado

![Resultado](resultado.png)

```text
theta1 = 30.0, v1 = 0.8660; theta2 = -60.0, v2 = 0.5000
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
