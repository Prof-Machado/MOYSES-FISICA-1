# **PROBLEMA 1.9 · POPULAÇÃO DA TERRA NO ANO 3000**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 1, Problema 9.

## Enunciado

A população atual da Terra é da ordem de 5 bilhões de pessoas e duplicou em menos de 50 anos. Se continuar duplicando a cada 50 anos, qual será a ordem de grandeza da população da Terra no ano 3000? Qual seria a área da superfície da Terra disponível por habitante nessa época, com as mesmas hipóteses?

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

## Como rodar

```bash
python solucao.py
```
