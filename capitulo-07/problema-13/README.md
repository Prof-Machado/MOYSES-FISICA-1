# **PROBLEMA 7.13 · O SATÉLITE SÍNCRONO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 7, Problema 13.

## Enunciado

Um satélite síncrono da Terra tem período de revolução de 24 h, de modo que permanece sempre acima do mesmo ponto da superfície. (a) Para uma órbita circular, a que distância do centro da Terra (em km e em raios terrestres) ele precisa ser colocado? (b) Que velocidade mínima seria preciso dar a um corpo na superfície da Terra para que ele atingisse essa órbita (desprezando a atmosfera)?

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

## Como rodar

```bash
python solucao.py
```
