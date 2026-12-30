# **PROBLEMA 7.6 · CORPO NO ARO PRESO A UMA MOLA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 7, Problema 6.

## Enunciado

Um pequeno corpo de massa $m = 300$ g está enfiado, sem atrito, num aro circular de raio $R = 1$ m, contido num plano vertical. Esse corpo é mantido preso a uma mola de constante elástica $k = 200$ N/m, cuja outra extremidade está fixa no ponto mais alto $C$ do aro. Quando a mola está relaxada, o corpo repousa no ponto mais baixo $B$ do aro. Erguendo o corpo até o ponto $A$, que forma um ângulo de $60^\circ$ com $B$ (medido a partir do centro $O$ do aro), e soltando-o em seguida a partir do repouso, pergunta-se com que velocidade o corpo chega a $B$.

## Solução

Comprimento relaxado da mola: $CB = 2R = 2$ m.

Em $A$: $\ CA = 2R\cos30^\circ = \sqrt3 = 1{,}732$ m, então a mola está **comprimida** de $0{,}268$ m. A altura de $A$ acima de $B$ é $R(1 - \cos60^\circ) = 0{,}5$ m.

$$\tfrac12mv_B^2 = \tfrac12k(0{,}268)^2 + mg(0{,}5) = 7{,}18 + 1{,}47 = 8{,}65\ \text{J}$$

$$v_B = \sqrt{\frac{2(8{,}65)}{0{,}3}} = 7{,}59\ \text{m/s}$$

## Resultado

![Resultado](resultado.png)

```text
CA = 1.7321 m, compressão = 0.2679 m; Uel = 7.180 J, Ug = 1.470 J; v = 7.59 m/s
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
