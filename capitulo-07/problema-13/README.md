# **PROBLEMA 7.13 · O SATÉLITE SÍNCRONO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 7, Problema 13.

## Enunciado

Um satélite geoestacionário completa uma volta em torno da Terra a cada 24 h, permanecendo sempre sobre o mesmo ponto da superfície. (a) Supondo órbita circular, calcule a que distância do centro da Terra ele deve ser colocado, em quilômetros e em raios terrestres. (b) Desprezando a atmosfera, qual é a velocidade mínima que um corpo deveria receber a partir da superfície terrestre para alcançar essa distância?

## Solução

**(a)** $\dfrac{GM}{r^2} = \omega^2r$, $\omega = 2\pi/T$:

$$r = \left(\frac{GMT^2}{4\pi^2}\right)^{1/3} = 4{,}22\times10^{4}\ \text{km} = 6{,}6\,R_T$$

**(b)** Velocidade mínima para o corpo chegar à distância $r$ (onde para, $v = 0$):

$$\tfrac12mv^2 - \frac{GMm}{R} = -\frac{GMm}{r} \Rightarrow v = \sqrt{2GM\left(\frac1R - \frac1r\right)} = 10{,}3\ \text{km/s}$$

(Para chegar lá já com a velocidade da órbita circular seriam necessários 10,8 km/s.)

## Resultado

![Resultado](resultado.png)

```text
(a) r = 42240 km = 6.63 R_T; (b) v = 10.31 km/s (com velocidade orbital: 10.76 km/s)
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
