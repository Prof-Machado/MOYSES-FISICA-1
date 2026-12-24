# **PROBLEMA 7.21 · A ESCADA ROLANTE**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 7, Problema 21.

## Enunciado

Uma escada rolante liga um andar de uma loja a outro 7,5 m acima. A escada tem 12 m de comprimento e se move a 0,60 m/s. (a) Qual deve ser a potência mínima do motor para transportar até 100 pessoas por minuto, com massa média de 70 kg? (b) Um homem de 70 kg sobe a escada (andando) em 10 s. Que trabalho o motor realiza sobre ele? (c) Se o homem, chegando ao meio, passa a descer a escada de modo a ficar sempre no meio dela, isso exige que o motor realize trabalho? Em caso afirmativo, com que potência?

## Solução

**(a)** $$P = \frac{100\times70\times9{,}8\times7{,}5}{60\ \text{s}} = 8{,}58\times10^{3}\ \text{W}$$

**(b)** O degrau sustenta o peso do homem e sobe com componente vertical $0{,}60\times\tfrac{7{,}5}{12} = 0{,}375$ m/s. Potência do motor sobre ele: $mg(0{,}375) = 257$ W; em 10 s:
$$W = 257\times10 = 2{,}57\times10^{3}\ \text{J}$$
(o resto da subida, até 5145 J, é trabalho das pernas dele).

**(c)** Sim: o degrau continua sustentando o peso e subindo a 0,375 m/s; o motor fornece **257 W**, que o homem gasta ao descer os degraus.

## Resultado

![Resultado](resultado.png)

```text
(a) 8575.0 W; (b) P = 257.25 W, W = 2572.5 J; (c) 257 W
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```
