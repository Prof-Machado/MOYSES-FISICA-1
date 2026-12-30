# **PROBLEMA 1.9 · POPULAÇÃO DA TERRA NO ANO 3000**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 1, Problema 9.

## Enunciado

A Terra abriga atualmente perto de 5 bilhões de pessoas, população que dobrou em menos de 50 anos. Supondo que essa duplicação siga ocorrendo nesse mesmo ritmo, determine a ordem de grandeza da quantidade de pessoas que viveriam no planeta no ano 3000. Mantendo essas mesmas hipóteses, estime também, para essa época, a área de superfície terrestre disponível, em média, por habitante.

## Solução

**Hipótese:** "atual" = ano 2000 (época do livro).

**Número de duplicações**

$$n = \frac{3000-2000}{50} = 20$$

**População**

$$P = 5\times10^{9}\times2^{20} = 5\times10^{9}\times1{,}05\times10^{6} \approx 5\times10^{15} \sim 10^{16}$$

**Área por habitante** (superfície da Terra, $R_T = 6{,}37\times10^{6}$ m)

$$a = \frac{4\pi R_T^2}{P} = \frac{5{,}1\times10^{14}\ \text{m}^2}{5{,}2\times10^{15}} \approx 0{,}1\ \text{m}^2$$

Um quadrado de ≈ 30 cm de lado por pessoa.

## Resultado

![Resultado](resultado.png)

```text
duplicações = 20
P = 5.2e+15 pessoas  ->  ordem 10^16
área por pessoa = 0.10 m²
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
