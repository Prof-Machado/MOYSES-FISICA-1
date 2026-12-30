# **PROBLEMA 2.13 · A BOLA DE VÔLEI E A REDE**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 2, Problema 13.

## Enunciado

Uma pessoa arremessa uma bola de vôlei para cima, soltando-a de uma posição bem rente ao solo. Subindo, a bola passa pela altura em que estaria a rede 0,3 s após o lançamento; descendo, ela cruza essa mesma altura de novo 1,7 s depois de ter sido solta. (a) Com que velocidade a bola saiu das mãos de quem a lançou? (b) Qual é a altura máxima, medida a partir do chão, que ela atinge nesse percurso? (c) A que altura do chão fica a rede?

## Solução

**(a)** Por simetria, o topo fica no meio dos dois instantes: $t_{topo} = (0{,}3+1{,}7)/2 = 1{,}0$ s. No topo $v = 0$:

$$v_0 = g\,t_{topo} = 9{,}8\ \text{m/s}$$

**(b)** $$h_{max} = \frac{v_0^2}{2g} = \frac{9{,}8^2}{2(9{,}8)} = 4{,}9\ \text{m}$$

**(c)** Pelo Problema 2.12, $z = g\,t_1 t_2/2$:

$$z = \frac{9{,}8\times0{,}3\times1{,}7}{2} \approx 2{,}5\ \text{m}$$

## Resultado

![Resultado](resultado.png)

```text
(a) v0 = 9.8 m/s
(b) h max = 4.90 m
(c) rede = 2.50 m
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
