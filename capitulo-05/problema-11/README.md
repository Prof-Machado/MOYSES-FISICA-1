# **PROBLEMA 5.11 · O PINTOR NA PLATAFORMA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 5, Problema 11.

## Enunciado

Uma plataforma de 40 kg, com um pintor de 80 kg em pé sobre ela, está suspensa por uma polia: a corda 1 fixa a polia ao teto, enquanto a corda que passa sobre a polia tem uma ponta (corda 2) amarrada à plataforma e a outra (corda 3) nas mãos do pintor. Ao puxar a corda 3, o pintor eleva a plataforma com aceleração $g/4$. Encontre as trações nas três cordas e a força que o pintor aplica sobre a plataforma.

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

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
