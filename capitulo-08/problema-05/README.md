# **PROBLEMA 8.5 · O REMADOR E A ESTACA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 8, Problema 5.

## Enunciado

Um remador de massa $m = 75$ kg ocupa inicialmente a popa de uma canoa de massa $M = 150$ kg e comprimento $L = 3$ m, parada e perpendicular à margem de um lago, com a proa tocando um barranco onde existe uma estaca. Deslocando-se da popa para a frente da embarcação, o remador faz a canoa recuar em relação à margem. Já na proa, ele ainda estica o braço e alcança $0{,}80$ m adiante dela. Despreze o efeito da água sobre o movimento e adote o ponto médio da canoa como seu CM. Verifique se, mesmo assim, o remador consegue tocar a estaca e, caso não consiga, calcule quanto lhe falta para isso.

## Solução

Sem força horizontal externa, o CM do sistema não se move. O remador anda $L = 3$ m em relação à canoa; a canoa recua $d$:

$$m(L - d) = Md \Rightarrow d = \frac{mL}{m+M} = \frac{75\times3}{225} = 1\ \text{m}$$

A proa fica a 1 m da margem; o braço alcança 0,8 m: **não consegue**, faltam **20 cm**.

## Resultado

![Resultado](resultado.png)

```text
recuo da canoa = 1.00 m; falta = 20 cm
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
