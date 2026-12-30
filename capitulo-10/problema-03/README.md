# **PROBLEMA 10.3 · ENERGIA NA ÓRBITA CIRCULAR**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 10, Problema 3.

## Enunciado

Para um corpo em movimento circular ao redor de um ponto que exerce força gravitacional, mostre que: (a) a energia mecânica total vale metade da energia potencial da órbita; (b) a rapidez do corpo cai com o inverso da raiz quadrada do raio orbital.

## Solução

Órbita circular: $\ \dfrac{mv^2}{r} = \dfrac{GMm}{r^2} \Rightarrow mv^2 = \dfrac{GMm}{r}$.

**(a)** $$E = \tfrac{1}{2}mv^2 - \frac{GMm}{r} = \frac{GMm}{2r} - \frac{GMm}{r} = -\frac{GMm}{2r} = \frac{U}{2}$$

**(b)** $$v = \sqrt{\frac{GM}{r}} \propto r^{-1/2}$$

## Resultado

![Resultado](resultado.png)

```text
r = 7.0e+06: E/U = 0.500; v*sqrt(r) = 2.000e+07
r = 2.8e+07: E/U = 0.500; v*sqrt(r) = 2.000e+07
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
