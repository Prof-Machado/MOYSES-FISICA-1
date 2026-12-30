# **PROBLEMA 9.16 · ALFA ESPALHADA POR NÊUTRON**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 9, Problema 16.

## Enunciado

Determine o maior ângulo de desvio possível quando uma partícula alfa sofre choque elástico com um nêutron parado, sabendo que a massa da alfa vale aproximadamente 4 vezes a do nêutron. Para esse ângulo específico, obtenha a fração da energia cinética inicial que passa ao nêutron ejetado, bem como o ângulo formado entre a trajetória desse nêutron e a direção original de incidência.

## Solução

CM: $V = \tfrac{4}{5}u$; a alfa tem no CM velocidade $w = u - V = \tfrac{u}{5}$. A velocidade final no laboratório é $\mathbf V + \mathbf w$ com $\mathbf w$ girando; o ângulo é máximo quando $\mathbf w \perp \mathbf v_\alpha$:

$$\sin\theta_{max} = \frac{w}{V} = \frac{1}{4} \Rightarrow \theta_{max} = 14{,}5°$$

Nessa situação $v_\alpha^2 = V^2 - w^2 = \tfrac{15}{25}u^2$: a alfa fica com 60% da energia; **o nêutron recebe 0,4**.

Recuo: $\mathbf p_n = 4m(\mathbf u - \mathbf v_\alpha) = 4mu\,(0{,}25;\ -0{,}194)$

$$\varphi = -37{,}8°$$

## Resultado

![Resultado](resultado.png)

```text
theta max = 14.48; fração para o nêutron = 0.400 (= 0.400); phi = -37.8
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
