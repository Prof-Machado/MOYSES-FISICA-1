# **PROBLEMA 12.1 · TEOREMA DOS EIXOS PERPENDICULARES**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 12, Problema 1.

## Enunciado

Mostre, para uma lâmina plana e fina com forma qualquer situada no plano $xy$ e origem $O$ nesse plano, que o momento de inércia relativo ao eixo normal $Oz$ equivale à soma dos momentos relativos aos eixos $Ox$ e $Oy$ contidos na lâmina, formando os três um terno ortogonal com vértice em $O$.

## Solução

Na placa todos os pontos têm $z = 0$. A distância de um elemento $dm$ a cada eixo é:

$$Oz:\ \sqrt{x^2 + y^2},\qquad Ox:\ \lvert y\rvert,\qquad Oy:\ \lvert x\rvert$$

$$I_z = \int(x^2 + y^2)\,dm = \int y^2\,dm + \int x^2\,dm = I_x + I_y$$

## Resultado

![Resultado](resultado.png)

```text
placa irregular: Ix = 0.18685, Iy = 0.35189, Ix + Iy = 0.53874, Iz = 0.53874
```

## Dossiê completo (LaTeX)

Derivação completa, em formato acadêmico: [SOLUÇÃO/solucao.tex](SOLUÇÃO/solucao.tex) · [SOLUÇÃO/solucao.pdf](SOLUÇÃO/solucao.pdf)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
