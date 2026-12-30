# **PROBLEMA 3.21 · QUANDO OS PONTEIROS COINCIDEM**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 3, Problema 21.

## Enunciado

Entre as 9h e as 10h, em que exato momento os ponteiros das horas e dos minutos de um relógio se sobrepõem? Já passado o meio-dia, qual é o primeiro horário em que os três ponteiros — horas, minutos e segundos — voltam todos a coincidir simultaneamente?

## Solução

Ângulos medidos a partir do 12, em graus, com $t$ em minutos: minutos $6t$, horas $0{,}5t$.

**Entre 9 h e 10 h** ($t$ contado das 9 h; o ponteiro das horas parte de 270°):

$$6t = 270 + 0{,}5t \Rightarrow t = \frac{270}{5{,}5} = 49{,}09\ \text{min} \;\Rightarrow\; 9\ \text{h}\ 49\ \text{min}\ 05{,}5\ \text{s}$$

**Os três ponteiros.** Minutos e horas coincidem a cada $12/11$ h, nos instantes $t_k = 43\,200\,k/11$ s após o meio-dia. Aí o ponteiro dos segundos está a $6t_k$ graus e o dos minutos a $0{,}1\,t_k$ graus; coincidem se a diferença for múltipla de 360°:

$$\frac{(6 - 0{,}1)\,43\,200\,k}{11} = 360\,m \;\Longleftrightarrow\; \frac{708\,k}{11} = m\ \text{inteiro}$$

Isso só ocorre para $k = 11$: os três voltam a coincidir apenas à **meia-noite**.

## Resultado

![Resultado](resultado.png)

```text
9 h 49 min 5.5 s
k= 1:  1.091 h após 12 h, ponteiro dos segundos a  130.9 graus do minuto
k= 2:  2.182 h após 12 h, ponteiro dos segundos a   98.2 graus do minuto
k= 3:  3.273 h após 12 h, ponteiro dos segundos a   32.7 graus do minuto
k= 4:  4.364 h após 12 h, ponteiro dos segundos a  163.6 graus do minuto
k= 5:  5.455 h após 12 h, ponteiro dos segundos a   65.5 graus do minuto
k= 6:  6.545 h após 12 h, ponteiro dos segundos a   65.5 graus do minuto
k= 7:  7.636 h após 12 h, ponteiro dos segundos a  163.6 graus do minuto
k= 8:  8.727 h após 12 h, ponteiro dos segundos a   32.7 graus do minuto
k= 9:  9.818 h após 12 h, ponteiro dos segundos a   98.2 graus do minuto
k=10: 10.909 h após 12 h, ponteiro dos segundos a  130.9 graus do minuto
k=11: 12.000 h após 12 h, ponteiro dos segundos a    0.0 graus do minuto
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
