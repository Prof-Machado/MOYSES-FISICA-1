# **PROBLEMA 1.16 · CÁLCULOS COM AREIA DE ARQUIMEDES**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 1, Problema 16.

## Enunciado

Arquimedes, em sua obra "Cálculos com Areia", desenvolveu uma notação própria para representar números extremamente grandes e, com ela, estimou quantos grãos de areia caberiam dentro do "Universo" tal como concebido em sua época — uma esfera cujo raio coincidia com a distância entre a Terra e o Sol. Em notação moderna, o valor por ele obtido seria inferior a 10⁵¹. Verifique se essa estimativa de Arquimedes está correta.

## Solução

Volume do "Universo" ($R = 1\ \text{UA} = 1{,}5\times10^{11}$ m):

$$V = \tfrac43\pi R^3 = 1{,}4\times10^{34}\ \text{m}^3$$

Grão de areia cúbico de lado $d$ (volume $d^3$): $N = V/d^3$.

| Grão $d$ | $N = V/d^3$ |
|---|---|
| 1 mm | $1{,}4\times10^{43}$ |
| 0,1 mm | $1{,}4\times10^{46}$ |
| 0,01 mm (pó finíssimo) | $1{,}4\times10^{49}$ |

Mesmo com grãos de 10 µm, $N < 10^{51}$: a cota de Arquimedes está correta.

## Resultado

![Resultado](resultado.png)

```text
d = 1 mm: N = 1.4e+43
d = 0.1 mm: N = 1.4e+46
d = 0.01 mm: N = 1.4e+49
V = 1.4e+34 m³  ->  N < 10^51 em todos os casos
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
