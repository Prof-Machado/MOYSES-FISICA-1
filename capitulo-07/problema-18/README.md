# **PROBLEMA 7.18 · BOLINHA NO CÍRCULO VERTICAL**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 7, Problema 18.

## Enunciado

Uma bolinha amarrada a um fio de comprimento $l = 1$ m gira num plano vertical. (a) Qual deve ser a velocidade da bolinha no ponto mais baixo $B$ para que ela descreva o círculo completo? (b) Com essa velocidade, a tensão do fio em $B$ difere em 4,41 N da tensão quando a bolinha passa pela posição horizontal $A$. Qual é a massa da bolinha?

## Solução

**(a)** No topo, o fio no limite de afrouxar: $mv_t^2/l = mg$. Energia de $B$ ao topo:

$$v_B^2 = v_t^2 + 4gl = 5gl \Rightarrow v_B = \sqrt{5(9{,}8)(1)} = 7{,}0\ \text{m/s}$$

**(b)** $T_B = mg + mv_B^2/l = 6mg$. Em $A$: $v_A^2 = v_B^2 - 2gl = 3gl$, $\ T_A = mv_A^2/l = 3mg$.

$$T_B - T_A = 3mg = 4{,}41 \Rightarrow m = \frac{4{,}41}{3(9{,}8)} = 0{,}15\ \text{kg}$$

## Resultado

![Resultado](resultado.png)

```text
vB = 7.00 m/s; m = 0.150 kg; TB - TA = 4.41 N
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```
