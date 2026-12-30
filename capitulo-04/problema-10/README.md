# **PROBLEMA 4.10 · ESCORREGADEIRA E PISCINA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 4, Problema 10.

## Enunciado

Para se jogar numa piscina, uma criança desce por um escorregador de 3 m de extensão, inclinado 30° em relação ao plano horizontal; a ponta inferior desse escorregador situa-se 3 m acima do nível da água. Calcule a que distância horizontal dessa ponta a criança cai na água.

## Solução

**Na escorregadeira** (sem atrito): $a = g\sin30^\circ = 4{,}9$ m/s², $v = \sqrt{2(4{,}9)(3)} = 5{,}42$ m/s, saindo a 30° abaixo da horizontal:

$$v_x = 4{,}70\ \text{m/s},\qquad v_y = 2{,}71\ \text{m/s (para baixo)}$$

**No ar**, queda de 3 m:

$$3 = 2{,}71\,t + 4{,}9\,t^2 \Rightarrow t = 0{,}553\ \text{s},\qquad x = v_x t = 2{,}6\ \text{m}$$

## Resultado

![Resultado](resultado.png)

```text
v = 5.422 m/s, t = 0.553 s, x = 2.60 m
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
