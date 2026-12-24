# **PROBLEMA 9.7 · O PÊNDULO DE NEWTON**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 9, Problema 7.

## Enunciado

Num brinquedo conhecido, uma série de bolinhas metálicas idênticas, suspensas por fios idênticos, estão todas em contato. Se $n$ bolas são deslocadas juntas e soltas, o efeito da colisão com as demais é transferir a velocidade $v$ com que colidem a um igual número de bolas na outra extremidade. (a) Supondo que a colisão transferisse uma velocidade $v'$ a $n'$ bolas da outra extremidade, sendo todas as colisões elásticas, mostre que necessariamente $n' = n$ e $v' = v$. (b) Para $n = 2$, supondo que o efeito fosse transferir velocidades $v_1$ e $v_2$ às duas bolas mais à direita, mostre que necessariamente $v_1 = v_2 = v$.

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

## Como rodar

```bash
python solucao.py
```
