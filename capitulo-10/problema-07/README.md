# **PROBLEMA 10.7 · O BURACO NEGRO DE LAPLACE**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 10, Problema 7.

## Enunciado

Em 1795, Laplace foi o primeiro a cogitar, em termos qualitativos, que um astro luminoso suficientemente denso e grande poderia reter a própria luz, tornando-se invisível a um observador externo — uma ideia pioneira do que hoje chamamos buraco negro. Ele considerou, como exemplo, um corpo com a densidade da Terra, porém com diâmetro cerca de 250 vezes superior ao solar. Esse argumento clássico carece de rigor relativístico, mas seu resultado pode ser reobtido com mecânica newtoniana: encontre a velocidade de escape de um astro hipotético com densidade terrestre, escrita em função do diâmetro, e identifique o diâmetro para o qual essa velocidade iguala a da luz.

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

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
