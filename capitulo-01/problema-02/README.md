# **PROBLEMA 1.2 · FOLHAS DE UMA ÁRVORE**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 1, Problema 2.

## Enunciado

Faça uma estimativa, em ordem de grandeza, do número de folhas que uma árvore possui. Novamente, trata-se de um problema de ordem de grandeza: proponha hipóteses plausíveis sobre o porte da árvore e sobre o tamanho de uma folha, e deduza o resultado a partir delas.

## Solução

**Hipóteses** (árvore de porte médio, como uma mangueira)

| Grandeza | Valor | Raciocínio |
|---|---|---|
| Copa | esfera de raio $R = 3$ m | árvore com ≈ 6 m de copa |
| Camadas de folhas | $k \approx 5$ | a luz atravessa poucas camadas: as folhas ficam perto da superfície da copa |
| Área de uma folha | $a \approx 50\ \text{cm}^2 = 5\times10^{-3}\ \text{m}^2$ | folha de ≈ 10 cm × 5 cm |

**Cálculo**

A área total de folhas é a superfície da copa vezes o número de camadas:

$$N = \frac{k\,4\pi R^2}{a} = \frac{5 \times 4\pi(3)^2}{5\times10^{-3}} \approx 1{,}1\times10^{5}$$

## Resultado

![Resultado](resultado.png)

```text
Superfície da copa: 113 m²
N = 1.1e+05 folhas  ->  ordem de grandeza 10^5
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
