# **PROBLEMA 12.10 · PLANO INCLINADO COM POLIA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 12, Problema 10.

## Enunciado

Considere um corpo de massa $m$ apoiado, sem atrito, sobre uma rampa que faz ângulo $\theta$ com a horizontal. Um fio liga esse corpo a um segundo corpo, de massa $m' > m$, que pende livremente ao lado da rampa; entre os dois trechos do fio há uma roldana real, de raio $R$ e massa $M$, que gira junto com o fio. Partindo-se tudo do repouso, obtenha, usando um balanço de energia, a rapidez $v$ com que $m'$ se move depois de descer uma altura $h$.

## Solução

$m'$ desce $h$; $m$ sobe $h\sin\theta$; a polia gira com $\omega = v/R$:

$$m'gh - mgh\sin\theta = \tfrac{1}{2}(m + m')v^2 + \tfrac{1}{2}\cdot\tfrac{1}{2}MR^2\frac{v^2}{R^2}$$

$$v^2 = \frac{2gh\,(m' - m\sin\theta)}{m + m' + M/2}$$

## Resultado

![Resultado](resultado.png)

```text
v = 3.2697 m/s; por dinâmica sqrt(2ah) = 3.2697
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
