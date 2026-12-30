# **PROBLEMA 8.6 · O SALTO DO MOCINHO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 8, Problema 6.

## Enunciado

Dois carrinhos de minério, idênticos e de massa $540$ kg cada, correm sem atrito num trilho horizontal, ambos com velocidade de $10$ m/s. No carrinho da frente vão o vilão (70 kg) e a mocinha (50 kg); no de trás vai apenas o mocinho (60 kg). Para socorrer a mocinha, o mocinho salta do seu carrinho para o carrinho da frente, chegando a este com velocidade $6$ m/s maior que a do carrinho que ele abandonou (medida no mesmo sentido do movimento). Determine a velocidade de cada carrinho depois que o mocinho completa o salto e chega ao carrinho da frente.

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

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
