# **PROBLEMA 9.7 · O PÊNDULO DE NEWTON**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 9, Problema 7.

## Enunciado

Um brinquedo bastante popular é formado por uma fileira de esferas metálicas iguais, cada uma pendurada por um fio idêntico a um mesmo suporte, todas inicialmente tocando-se. Afastando-se $n$ dessas esferas em conjunto e soltando-as, observa-se que o choque com as demais faz exatamente $n$ esferas, do lado oposto, saírem disparadas com a mesma velocidade $v$ do impacto. (a) Admita, por hipótese, que esse choque pudesse resultar numa velocidade $v'$ distinta para um número $n'$ diferente de esferas na outra ponta; mostre que, sendo todas as colisões elásticas, isso só é compatível com $n'=n$ e $v'=v$. (b) Para o caso $n=2$, supondo que as duas esferas mais à direita saíssem com velocidades $v_1$ e $v_2$ possivelmente distintas, mostre que necessariamente $v_1=v_2=v$.

## Solução

(Bolas de massa $m$; as que não saem ficam paradas.)

**(a)** Momento e energia:

$$nv = n'v',\qquad nv^2 = n'v'^2$$

Dividindo: $v' = v$, e então $n' = n$.

**(b)** $$v_1 + v_2 = 2v,\qquad v_1^2 + v_2^2 = 2v^2$$

$(v_1 + v_2)^2 = 4v^2 \Rightarrow 2v_1v_2 = 2v^2 \Rightarrow v_1v_2 = v^2$. Soma $2v$ e produto $v^2$: as duas são raízes de $(x - v)^2 = 0$, logo $v_1 = v_2 = v$.

## Resultado

![Resultado](resultado.png)

```text
n = 1: só n' = 1 com v' = 1.0
n = 2: só n' = 2 com v' = 1.0
n = 3: só n' = 3 com v' = 1.0
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
