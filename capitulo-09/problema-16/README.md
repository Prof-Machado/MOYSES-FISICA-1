# **PROBLEMA 9.16 · ALFA ESPALHADA POR NÊUTRON**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 9, Problema 16.

## Enunciado

Qual é o ângulo máximo de espalhamento elástico de uma partícula alfa por um nêutron em repouso (massa da alfa ≈ 4 × massa do nêutron)? Nesse ângulo, que fração da energia cinética incidente vai para o nêutron, e qual é o ângulo entre a direção do recuo e a de incidência?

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

## Como rodar

```bash
python solucao.py
```
