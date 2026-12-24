# **PROBLEMA 8.6 · O SALTO DO MOCINHO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 8, Problema 6.

## Enunciado

No fundo de uma mina abandonada, o vilão (70 kg), levando a mocinha (50 kg) como refém, foge num carrinho de minério de 540 kg que corre sem atrito num trilho horizontal a 10 m/s. O mocinho (60 kg) vem logo atrás, num carrinho idêntico, à mesma velocidade. Para salvar a mocinha, ele pula de um carrinho para o outro com velocidade de 6 m/s em relação ao carrinho que deixa para trás. Calcule a velocidade de cada carrinho depois que o mocinho atingiu o carrinho da frente.

## Solução

**Carrinho de trás** (600 kg com o mocinho). Depois do pulo, carrinho a $V_t$ e mocinho a $V_t + 6$:

$$600\times10 = 540\,V_t + 60\,(V_t + 6) \Rightarrow V_t = 9{,}4\ \text{m/s}$$

Mocinho: $15{,}4$ m/s em relação ao solo.

**Carrinho da frente** (660 kg) recebe o mocinho:

$$660\times10 + 60\times15{,}4 = 720\,V_f \Rightarrow V_f = 10{,}45\ \text{m/s}$$

## Resultado

![Resultado](resultado.png)

```text
trás: 9.40 m/s; mocinho: 15.40 m/s; frente: 10.450 m/s
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```
