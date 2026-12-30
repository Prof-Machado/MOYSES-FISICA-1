# **PROBLEMA 6.2 · O SUPORTE RETIRADO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 6, Problema 2.

## Enunciado

Dois blocos, $M = 3$ kg e $m = 1$ kg, estão conectados por um fio ideal que passa sobre uma polia fixa. O bloco $m$ fica sobre o chão, enquanto $M$ repousa apoiado num suporte S, a $d = 2$ m de altura. De repente, em certo instante, o suporte é removido. (a) Determine, pela conservação de energia, com que rapidez $M$ atinge o solo. (b) Confirme esse valor obtendo a aceleração do sistema diretamente a partir das equações de Newton.

## Solução

**(a)** $M$ desce $d$ e $m$ sobe $d$, com a mesma velocidade:

$$(M - m)\,g\,d = \tfrac12(M+m)v^2 \Rightarrow v = \sqrt{\frac{2(M-m)gd}{M+m}} = \sqrt{\frac{2(2)(9{,}8)(2)}{4}} = 4{,}43\ \text{m/s}$$

**(b)** Máquina de Atwood: $a = \dfrac{M-m}{M+m}\,g = 4{,}9$ m/s²; $\ v = \sqrt{2ad} = \sqrt{19{,}6} = 4{,}43$ m/s ✓

## Resultado

![Resultado](resultado.png)

```text
(a) v = 4.427 m/s; (b) a = 4.90 m/s², v = 4.427 m/s
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
