# **PROBLEMA 9.13 · ÁTOMO CONTRA MOLÉCULA DE HIDROGÊNIO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 9, Problema 13.

## Enunciado

Um átomo de hidrogênio com velocidade $v$ colide, de modo elástico, com uma molécula de hidrogênio parada, sofrendo desvio de 45°. Determine: (a) a velocidade do átomo logo após o choque; (b) a direção em que a molécula passa a se mover (tomando como referência a direção original do átomo) e o módulo dessa velocidade.

## Solução

Massas $m$ e $2m$. Momento: $\ 2m\mathbf v_2 = m(\mathbf v - \mathbf v_1)$, logo

$$4v_2^2 = v^2 - 2vv_1\cos45° + v_1^2$$

Energia: $\ v^2 = v_1^2 + 2v_2^2$. Eliminando $v_2$:

$$3v_1^2 - \sqrt2\,vv_1 - v^2 = 0 \Rightarrow v_1 = \frac{\sqrt2 + \sqrt{14}}{6}\,v = 0{,}859\,v$$

**(b)** $v_2^2 = \tfrac{1}{2}(v^2 - v_1^2) \Rightarrow v_2 = 0{,}362\,v$, e

$$\tan\varphi = -\frac{v_1\sin45°}{v - v_1\cos45°} \Rightarrow \varphi = -57{,}1°$$

(do outro lado da direção incidente).

## Resultado

![Resultado](resultado.png)

```text
v1 = 0.8593 v; v2 = 0.3617 v; phi = -57.1 graus; energia: 1.000000
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
