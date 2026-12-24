# **PROBLEMA 2.13 · A BOLA DE VÔLEI E A REDE**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 2, Problema 13.

## Enunciado

Uma bola de vôlei lançada verticalmente para cima, de um ponto próximo do chão, passa pela altura da rede 0,3 s depois, subindo, e volta a passar por ela, descendo, 1,7 s depois do arremesso. (a) Qual é a velocidade inicial da bola? (b) Até que altura máxima ela sobe? (c) Qual é a altura da rede?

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

## Como rodar

```bash
python solucao.py
```
