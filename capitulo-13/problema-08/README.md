# **PROBLEMA 13.8 · O DESVIO DO FIO DE PRUMO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 13, Problema 8.

## Enunciado

Existe uma latitude $\lambda$ na qual o desvio angular entre a vertical indicada por um fio de prumo e a direção radial exata (apontando ao centro do planeta) atinge seu valor máximo. Identifique essa latitude e calcule o valor desse desvio máximo.

## Solução

A força centrífuga $m\omega^2R\cos\lambda$ é perpendicular ao eixo; sua componente perpendicular à vertical radial vale $m\omega^2R\cos\lambda\sin\lambda$. Como $\omega^2R \ll g$:

$$\delta \approx \frac{\omega^2R}{g}\sin\lambda\cos\lambda = \frac{\omega^2R}{2g}\sin2\lambda$$

Máximo em $\lambda = 45°$ (N ou S):

$$\delta_{max} = \frac{\omega^2R}{2g} = \frac{(7{,}29\times10^{-5})^2\times6{,}37\times10^6}{2\times9{,}8} = 1{,}7\times10^{-3}\ \text{rad} \approx 0{,}1°$$

## Resultado

![Resultado](resultado.png)

```text
delta max = 0.0990 graus em lambda = 44.8
```

## Dossiê completo (LaTeX)

[SOLUÇÃO/solucao.pdf](SOLUÇÃO/solucao.pdf) · [SOLUÇÃO/solucao.tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
