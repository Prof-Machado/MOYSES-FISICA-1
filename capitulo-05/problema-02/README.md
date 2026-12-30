# **PROBLEMA 5.2 · ONDE A LUA EQUILIBRA A TERRA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 5, Problema 2.

## Enunciado

Partindo dos mesmos dados de raio e densidade do problema anterior, encontre, ao longo da reta que une os centros da Terra e da Lua, a fração da distância total (medida a partir do centro terrestre) em que a força de atração da Terra se anula com a força de atração lunar.

## Solução

$M \propto \rho R^3$:
$$\frac{M_L}{M_T} = \frac{3{,}34}{5{,}52}\left(\frac{1738}{6371}\right)^3 = 0{,}0123$$

À distância $x$ da Terra (distância total $D$):
$$\frac{M_T}{x^2} = \frac{M_L}{(D-x)^2} \Rightarrow \frac{x}{D} = \frac{1}{1 + \sqrt{M_L/M_T}} = \frac{1}{1{,}111} = 0{,}90$$

## Resultado

![Resultado](resultado.png)

```text
ML/MT = 0.01228; x/D = 0.9002
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
