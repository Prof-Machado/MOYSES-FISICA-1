# **PROBLEMA 5.20 · ELÉTRONS ENTRE PLACAS DEFLETORAS**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 5, Problema 20.

## Enunciado

Horizontalmente, com velocidade de $3\times10^{6}$ m/s, um feixe de elétrons atravessa uma região de 2 cm entre placas defletoras, onde atua um campo elétrico vertical de 1 kV/m. Determine o ângulo de desvio do feixe e sua rapidez ao deixar essa região.

## Solução

$$t = \frac{0{,}02}{3\times10^{6}} = 6{,}67\times10^{-9}\ \text{s},\qquad a = \frac{eE}{m_e} = \frac{1{,}60\times10^{-19}\times10^{3}}{9{,}11\times10^{-31}} = 1{,}76\times10^{14}\ \text{m/s}^2$$

$$v_y = at = 1{,}17\times10^{6}\ \text{m/s},\qquad \tan\theta = \frac{1{,}17}{3} \Rightarrow \theta = 21{,}3^\circ$$

$$v = \sqrt{3^2 + 1{,}17^2}\times10^{6} = 3{,}2\times10^{6}\ \text{m/s}$$

> **Resposta do livro:** O livro dá 44,4° e $4{,}2\times10^{6}$ m/s, valores que correspondem a um campo cerca de 2,5 vezes maior; com 1 kV/m e 2 cm resulta o valor acima.

## Resultado

![Resultado](resultado.png)

```text
t = 6.667e-09 s, vy = 1.172e+06 m/s, theta = 21.3 graus, v = 3.221e+06 m/s
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
