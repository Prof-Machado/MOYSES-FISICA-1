# **PROBLEMA 1.5 · GRÃOS DE AREIA E ÁTOMOS NUM GRÃO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 1, Problema 5.

## Enunciado

(a) Para uma praia que você conheça (por exemplo, Copacabana), calcule aproximadamente quantos grãos de areia ela contém ao todo. (b) Depois, avalie quantos átomos há dentro de um único desses grãos. Compare as duas ordens de grandeza encontradas.

## Solução

**Hipóteses**

| Grandeza | Valor |
|---|---|
| Praia de Copacabana | 4 km × 100 m de faixa de areia, 3 m de profundidade |
| Grão | esfera de diâmetro $d = 0{,}5$ mm; os grãos ocupam ≈ 60 % do volume |
| Areia | quartzo, SiO₂: $\rho = 2{,}65\ \text{g/cm}^3$, $M = 60$ g/mol, 3 átomos por molécula |

**(a) Grãos na praia**

$$v_g = \frac{\pi d^3}{6} = 6{,}5\times10^{-11}\ \text{m}^3,\qquad
N_g = \frac{0{,}6\,V}{v_g} = \frac{0{,}6\times(4000\times100\times3)}{6{,}5\times10^{-11}} \approx 1{,}1\times10^{16}$$

**(b) Átomos num grão**

$$m = \rho\,v_g = 1{,}7\times10^{-4}\ \text{g},\qquad
N_a = 3\,\frac{m}{M}\,N_A = 3\times\frac{1{,}7\times10^{-4}}{60}\times6{,}02\times10^{23} \approx 5\times10^{18}$$

**Comparação:** $N_a/N_g \approx 5\times10^{2}$. Um único grão tem centenas de vezes mais átomos do que a praia inteira tem grãos.

## Resultado

![Resultado](resultado.png)

```text
(a) grãos na praia  N_g = 1.1e+16
(b) átomos num grão N_a = 5.2e+18
N_a / N_g = 475
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
