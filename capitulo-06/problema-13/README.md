# **PROBLEMA 6.13 · BLOCO CONTRA A MOLA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 6, Problema 13.

## Enunciado

Um bloco de massa $m = 5$ kg desliza sobre uma mesa horizontal com coeficientes de atrito cinético 0,5 e estático 0,6 e colide com uma mola de massa desprezível, de constante $k = 250$ N/m, inicialmente relaxada. O bloco atinge a mola a 1 m/s. (a) Qual é a deformação máxima da mola? (b) O que acontece depois que a mola atinge a deformação máxima? (c) Que fração da energia inicial é dissipada pelo atrito nesse processo?

## Solução

**(a)** $\ \tfrac12mv^2 = \tfrac12kx^2 + \mu_c mgx \Rightarrow 2{,}5 = 125x^2 + 24{,}5x$
$$x = 0{,}074\ \text{m} = 7{,}4\ \text{cm}$$

**(b)** A mola empurra com $kx = 18{,}5$ N, menos que o atrito estático máximo $\mu_e mg = 29{,}4$ N: o bloco **fica parado**, com a mola comprimida.

**(c)** Dissipado: $\mu_c mgx = 24{,}5(0{,}074) = 1{,}82$ J de 2,5 J, isto é, **73%** (os 27% restantes ficam guardados na mola).

## Resultado

![Resultado](resultado.png)

```text
(a) x = 7.41 cm; (b) kx = 18.5 N < 29.4 N; (c) 1.814 J de 2.5 J = 72.6%
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```
