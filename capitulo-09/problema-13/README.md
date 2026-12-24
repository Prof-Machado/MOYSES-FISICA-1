# **PROBLEMA 9.13 · ÁTOMO CONTRA MOLÉCULA DE HIDROGÊNIO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 9, Problema 13.

## Enunciado

Um átomo de hidrogênio, com velocidade $v$, colide elasticamente com uma molécula de hidrogênio em repouso e sofre deflexão de 45°. Calcule: (a) a velocidade do átomo após a colisão; (b) a direção de movimento da molécula (em relação à direção inicial do átomo) e sua velocidade.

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

## Como rodar

```bash
python solucao.py
```
