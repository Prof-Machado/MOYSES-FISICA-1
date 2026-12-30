# **PROBLEMA 12.15 · BOLA ROLANDO SOBRE O DOMO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 12, Problema 15.

## Enunciado

No topo de uma cúpula hemisférica lisa, de raio $R$, repousa uma bola homogênea de raio $r$; a bola começa então a rolar, sem escorregar, descendo pela superfície curva da cúpula. (a) Determine o ângulo $\theta$, medido a partir da vertical que passa pelo centro da cúpula, no instante em que a bola perde contato com a superfície. (b) Obtenha a rapidez $v$ da bola nesse instante.

## Solução

O centro da bola anda num círculo de raio $R + r$. Energia (esfera: $K = \tfrac{7}{10}mv^2$):

$$mg(R + r)(1 - \cos\theta) = \tfrac{7}{10}mv^2$$

Deixa a superfície quando a normal se anula: $\ mg\cos\theta = \dfrac{mv^2}{R + r}$.

$$\cos\theta = \tfrac{10}{7}(1 - \cos\theta) \Rightarrow \cos\theta = \frac{10}{17},\quad \theta \approx 54°$$

$$v^2 = \frac{10}{17}\,g\,(R + r)$$

## Resultado

![Resultado](resultado.png)

```text
theta = 54.0 graus; v²/g(R+r) = 0.5882; partícula sem rolar: 48.2 graus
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
