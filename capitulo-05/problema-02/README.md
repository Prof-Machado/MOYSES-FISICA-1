# **PROBLEMA 5.2 · ONDE A LUA EQUILIBRA A TERRA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 5, Problema 2.

## Enunciado

Com os dados do problema anterior, calcule que fração da distância Terra–Lua é preciso percorrer (a partir da Terra) para que a atração gravitacional da Terra seja compensada pela da Lua.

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

## Como rodar

```bash
python solucao.py
```
