# **PROBLEMA 8.3 · O RECUO DO CANHÃO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 8, Problema 3.

## Enunciado

Monta-se, sobre uma carreta cuja massa total (incluindo o canhão) soma $M = 5000$ kg, um canhão orientado a $30^\circ$ acima da horizontal. Ao ser disparada, uma bala de massa $m = 50$ kg deixa a boca do canhão com velocidade $v = 300$ m/s. Determine: (a) com que velocidade a carreta começa a recuar; (b) qual a distância percorrida pela carreta até parar, sabendo que o coeficiente de atrito cinético entre ela e o solo vale $\mu_c = 0{,}7$.

## Solução

**(a)** Só o momento horizontal se conserva (o solo absorve o vertical):

$$MV = mv\cos30° \Rightarrow V = \frac{50\times300\times0{,}866}{5000} = 2{,}6\ \text{m/s}$$

**(b)** O atrito freia a carreta com $a = \mu_cg$:

$$d = \frac{V^2}{2\mu_cg} = \frac{2{,}6^2}{2\times0{,}7\times9{,}8} = 0{,}49\ \text{m}$$

## Resultado

![Resultado](resultado.png)

```text
(a) V = 2.598 m/s; (b) d = 0.492 m
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
