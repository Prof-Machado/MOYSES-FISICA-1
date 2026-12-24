# **PROBLEMA 7.6 · CORPO NO ARO PRESO A UMA MOLA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 7, Problema 6.

## Enunciado

Um corpo de massa $m = 300$ g, enfiado num aro circular de raio $R = 1$ m num plano vertical, está preso por uma mola de constante $k = 200$ N/m ao ponto $C$, no topo do aro. Com a mola relaxada, o corpo fica em $B$, no ponto mais baixo. Soltando o corpo do repouso no ponto $A$, a 60° de $B$ (medido no centro $O$), com que velocidade ele chega a $B$?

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

## Como rodar

```bash
python solucao.py
```
