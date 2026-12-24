# **PROBLEMA 5.11 · O PINTOR NA PLATAFORMA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 5, Problema 11.

## Enunciado

Um pintor está sobre uma plataforma suspensa de uma polia (figura): a corda 1 prende a polia ao teto; a corda passa pela polia, com um lado (2) preso à plataforma e o outro (3) puxado pelo pintor. Puxando a corda em 3, ele faz a plataforma subir com aceleração $g/4$. O pintor tem 80 kg e a plataforma 40 kg. Calcule as tensões nas cordas 1, 2 e 3 e a força que o pintor exerce sobre a plataforma.

## Solução

Polia ideal: $T_2 = T_3 = T$.

**Pintor + plataforma** (120 kg), puxados para cima pelas cordas 2 e 3:
$$2T - 120g = 120\,\frac g4 \Rightarrow T = 75g = 735\ \text{N}$$

**Corda 1** segura a polia: $T_1 = 2T = 1470$ N.

**Pintor** (80 kg): corda 3 para cima, normal $N$ da plataforma para cima, peso:
$$T + N - 80g = 80\,\frac g4 \Rightarrow N = 100g - 75g = 25g = 245\ \text{N}$$

Pela 3ª lei, o pintor empurra a plataforma para baixo com 245 N.

## Resultado

![Resultado](resultado.png)

```text
T2 = T3 = 735 N, T1 = 1470 N, N = 245 N
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```
