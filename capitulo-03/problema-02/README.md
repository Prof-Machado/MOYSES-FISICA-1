# **PROBLEMA 3.2 · BRASÍLIA, BELÉM, MANAUS**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 3, Problema 2.

## Enunciado

Partindo de Brasília, um jato segue rumo norte até Belém — trajeto de 1630 km — concluído em 2 h 10 min. Na sequência, muda de rota para o oeste e alcança Manaus, cidade situada 1290 km além de Belém, levando mais 1 h 50 min de voo. Determine: (a) o vetor deslocamento total da aeronave; (b) o vetor velocidade média entre Brasília e Belém; (c) o vetor velocidade média considerando o percurso completo entre Brasília e Manaus.

## Solução

Eixos: $x$ para leste, $y$ para norte.

**(a)** $\vec d = (-1290,\ 1630)$ km, $|\vec d| = \sqrt{1290^2+1630^2} = 2079$ km, direção $\arctan(1290/1630) = 38{,}4^\circ$ a oeste do norte.

**(b)** $\vec v = \dfrac{1630\ \text{km}}{2{,}167\ \text{h}}\,\hat y = 752\ \text{km/h}$ para o norte.

**(c)** tempo total 4 h: $\vec v = \dfrac{\vec d}{4\ \text{h}} = (-322{,}5,\ 407{,}5)$ km/h, $|\vec v| = 520$ km/h a 38,4° a oeste do norte.

> **Resposta do livro:** O livro dá 730 km/h e 508 km/h em (b) e (c); com os tempos do enunciado (2 h 10 min e 4 h) as contas dão 752 km/h e 520 km/h.

## Resultado

![Resultado](resultado.png)

```text
(a) |d| = 2079 km, 38.4 graus a oeste do norte
(b) v = 752 km/h para o norte
(c) v = (-322.5, 407.5) km/h, |v| = 520 km/h
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
