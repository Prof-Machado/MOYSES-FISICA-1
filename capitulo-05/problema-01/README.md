# **PROBLEMA 5.1 · O PULO NA LUA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 5, Problema 1.

## Enunciado

Com o traje espacial completo, um astronauta salta na Terra até uma altura máxima de 60 cm. Supondo o mesmo impulso na Lua, até que altura ele chegaria lá? Para os cálculos, use raio médio de 6371 km e densidade média de 5,52 g/cm³ para a Terra, e raio médio de 1738 km e densidade média de 3,34 g/cm³ para a Lua.

## Solução

$g = GM/R^2$ com $M = \tfrac43\pi R^3\rho$: $\ g = \tfrac43\pi G\rho R \;\Rightarrow\; g \propto \rho R$.

$$\frac{g_L}{g_T} = \frac{3{,}34\times1738}{5{,}52\times6371} = 0{,}165$$

Com o mesmo impulso (mesma velocidade inicial), $h = v_0^2/2g \propto 1/g$:

$$h_L = \frac{0{,}60}{0{,}165} = 3{,}6\ \text{m}$$

## Resultado

![Resultado](resultado.png)

```text
gL/gT = 0.1651; h_Lua = 3.63 m
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
