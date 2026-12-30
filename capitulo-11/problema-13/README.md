# **PROBLEMA 11.13 · DUAS MASSAS NUMA MOLA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 11, Problema 13.

## Enunciado

Duas partículas, ambas de massa $m$, estão ligadas às extremidades de uma mola sem massa, cujo comprimento natural (sem deformação) é $l_0$. Parte-se de uma situação em que a mola está esticada até o dobro de $l_0$; nesse instante, cada partícula recebe uma velocidade de módulo $v_0$, perpendicular ao eixo da mola, sendo os sentidos dessas duas velocidades opostos entre si. Sabe-se que a constante elástica satisfaz $kl_0^2=6mv_0^2$. Determine as componentes radial e transversal, $v_r$ e $v_\theta$, da velocidade de cada partícula no instante em que a mola volta a atingir seu comprimento natural $l_0$.

## Solução

CM parado no meio da mola. Momento angular (cada partícula a $l_0$ do CM no início e a $l_0/2$ no fim):

$$2mv_0l_0 = 2mv_\theta\frac{l_0}{2} \Rightarrow v_\theta = 2v_0$$

Energia (a mola começa esticada de $l_0$):

$$2\cdot\tfrac{1}{2}mv_0^2 + \tfrac{1}{2}kl_0^2 = 2\cdot\tfrac{1}{2}m(v_r^2 + v_\theta^2)$$

$$mv_0^2 + 3mv_0^2 = m(v_r^2 + 4v_0^2) \Rightarrow v_r = 0$$

## Resultado

![Resultado](resultado.png)

```text
v_theta = 2.0; v_r² = 0.000000
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
