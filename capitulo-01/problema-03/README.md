# **PROBLEMA 1.3 · DÍVIDA EXTERNA EM NOTAS DE R$ 1,00**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 1, Problema 3.

## Enunciado

Suponha que a dívida externa de um país fosse paga inteiramente em cédulas de R\$ 1,00. Estime o volume total que essas notas ocupariam. Em seguida, imaginando que todas elas pudessem ser empilhadas uma sobre a outra, estime a altura alcançada por essa pilha.

## Solução

**Hipóteses** (época da 4ª edição do livro, 2002–2003)

| Grandeza | Valor |
|---|---|
| Dívida externa | ≈ US\$ 230 bilhões |
| Câmbio | ≈ R\$ 3,00 por dólar → $D \approx 7\times10^{11}$ reais = $7\times10^{11}$ notas |
| Nota de R\$ 1,00 | 14 cm × 6,5 cm, espessura $e \approx 0{,}1$ mm |

**Volume**

$$V = N\,(c\,l\,e) = 7\times10^{11}\times(0{,}14\times0{,}065\times10^{-4})\ \text{m}^3 \approx 6\times10^{5}\ \text{m}^3$$

(um cubo de ≈ 85 m de lado)

**Altura da pilha**

$$h = N\,e = 7\times10^{11}\times10^{-4}\ \text{m} = 7\times10^{7}\ \text{m} = 7\times10^{4}\ \text{km}$$

≈ 5 diâmetros da Terra, ou ≈ 1/5 da distância Terra–Lua.

## Resultado

![Resultado](resultado.png)

```text
N = 6.9e+11 notas
V = 6.3e+05 m³ (cubo de 86 m de lado)
h = 6.9e+07 m = 7e+04 km
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
