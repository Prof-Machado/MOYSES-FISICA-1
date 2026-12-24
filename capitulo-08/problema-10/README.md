# **PROBLEMA 8.10 · CM DA BARRA DOBRADA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 8, Problema 10.

## Enunciado

Uma barra cilíndrica homogênea de 3 m de comprimento é dobrada duas vezes em ângulo reto, a intervalos de 1 m, formando três arestas consecutivas de um cubo (figura: de $O$ ao longo de $x$, depois paralela a $y$, depois paralela a $z$). Ache as coordenadas do centro de massa da barra.

## Solução

Três trechos de mesma massa; o CM de cada um está no ponto médio:

| trecho | ponto médio (m) |
|---|---|
| $O \to (1,0,0)$ | $(0{,}5;\ 0;\ 0)$ |
| $(1,0,0) \to (1,1,0)$ | $(1;\ 0{,}5;\ 0)$ |
| $(1,1,0) \to (1,1,1)$ | $(1;\ 1;\ 0{,}5)$ |

$$\mathbf R_{CM} = \frac13\sum \mathbf r_i = \left(\frac56,\ \frac12,\ \frac16\right)\ \text{m}$$

## Resultado

![Resultado](resultado.png)

```text
CM = [0.8333 0.5    0.1667]
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```
