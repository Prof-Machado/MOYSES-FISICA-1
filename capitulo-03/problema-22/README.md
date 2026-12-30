# **PROBLEMA 3.22 · RODAS LIGADAS POR CORREIA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 3, Problema 22.

## Enunciado

Por meio de uma correia inextensível e sem escorregamento, uma roda de 30 cm de raio transfere seu giro a uma segunda roda, de 20 cm de raio. Partindo do repouso com aceleração angular constante, a roda maior gasta 1 min até alcançar sua rotação de regime, completando 540 voltas nesse processo. Uma vez estabelecido o regime permanente, quais são, nesse momento, a rapidez angular da roda menor e a rapidez com que a correia se desloca?

## Solução

Aceleração uniforme a partir do repouso: $\theta = \tfrac12\omega t$.

$$\omega_1 = \frac{2\theta}{t} = \frac{2(540)(2\pi)}{60} = 113{,}1\ \text{rad/s}\ (1080\ \text{rpm})$$

Correia: $v = \omega_1 R_1 = 113{,}1(0{,}30) = 33{,}9$ m/s.

Roda menor: $\omega_2 = v/R_2 = 33{,}9/0{,}20 = 170$ rad/s (1620 rpm).

## Resultado

![Resultado](resultado.png)

```text
w1 = 113.1 rad/s; v = 33.93 m/s; w2 = 169.6 rad/s = 1620 rpm
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
