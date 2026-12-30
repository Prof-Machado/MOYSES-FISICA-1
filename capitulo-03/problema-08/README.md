# **PROBLEMA 3.8 · O JATO DA MANGUEIRA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 3, Problema 8.

## Enunciado

O bico de uma mangueira, posicionado 1,5 m acima do chão, dispara um jato de água inclinado 30° em relação ao solo, que alcança um canteiro situado a 15 m de distância horizontal. Calcule: (a) a rapidez com que a água deixa o bico; (b) a altura máxima atingida pelo jato.

## Solução

Trajetória a partir do bico ($y_0 = 1{,}5$ m), chegando ao chão em $x = 15$ m:

$$0 = 1{,}5 + x\tan30^\circ - \frac{g\,x^2}{2v_0^2\cos^2 30^\circ}$$

**(a)** $$v_0^2 = \frac{g\,x^2}{2\cos^2 30^\circ\,(1{,}5 + x\tan30^\circ)} = \frac{9{,}8\times225}{1{,}5\times10{,}16} = 144{,}7 \Rightarrow v_0 = 12{,}0\ \text{m/s}$$

**(b)** $$H = 1{,}5 + \frac{(v_0\sin30^\circ)^2}{2g} = 1{,}5 + 1{,}85 = 3{,}35\ \text{m}$$

## Resultado

![Resultado](resultado.png)

```text
(a) v0 = 12.03 m/s
(b) H = 3.35 m
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
