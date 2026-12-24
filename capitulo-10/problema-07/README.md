# **PROBLEMA 10.7 · O BURACO NEGRO DE LAPLACE**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 10, Problema 7.

## Enunciado

Em 1795 Laplace antecipou a existência de buracos negros: "Uma estrela luminosa de mesma densidade que a Terra, cujo diâmetro fosse 250 vezes maior que o do Sol, não permitiria, em consequência de sua atração, que os seus raios luminosos nos atingissem". Embora o raciocínio não-relativístico não se justifique, deduza o resultado: calcule a velocidade de escape de uma estrela hipotética com a densidade da Terra em função do diâmetro e ache o diâmetro crítico.

## Solução

$$v_e = \sqrt{\frac{2GM}{R}} = \sqrt{\frac{8\pi G\rho}{3}}\;R = \sqrt{\frac{2\pi G\rho}{3}}\;D$$

proporcional ao diâmetro. Condição crítica $v_e = c$:

$$D = c\sqrt{\frac{3}{2\pi G\rho}} = 3{,}4\times10^{11}\ \text{m}$$

Com o diâmetro do Sol $1{,}39\times10^{9}$ m: $\ D \approx 246\,D_{Sol} \approx 250\,D_{Sol}$.

## Resultado

![Resultado](resultado.png)

```text
D = 3.416e+11 m = 245 diâmetros solares
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```
