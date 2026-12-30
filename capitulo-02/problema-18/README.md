# **PROBLEMA 2.18 · DERIVADA DA INTEGRAL**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 2, Problema 18.

## Enunciado

Fixando o limite inferior em $a$ e deixando o limite superior $x$ variar, a integral define a função $F(x) = \int_a^x f(x')\,dx'$. Demonstre que a derivada dessa função satisfaz $dF/dx = f(x)$, o que mostra ser a integração a operação inversa da derivada. Dica: recorra ao significado geométrico da integral.

## Solução

$F(x)$ é a área sob $f$ entre $a$ e $x$. Aumentando $x$ de $\Delta x$, a área cresce de uma faixa estreita (gráfico):

$$F(x+\Delta x) - F(x) = \int_x^{x+\Delta x} f(x')\,dx' \approx f(x)\,\Delta x$$

A faixa é quase um retângulo de altura $f(x)$ e largura $\Delta x$; o erro (o "triângulo" do topo) é de ordem $\Delta x^2$. Dividindo por $\Delta x$ e fazendo $\Delta x \to 0$:

$$\frac{dF}{dx} = \lim_{\Delta x\to0}\frac{F(x+\Delta x)-F(x)}{\Delta x} = f(x)\ \ \blacksquare$$

## Resultado

![Resultado](resultado.png)

```text
h = 0.1: [F(x+h)-F(x)]/h = 1.99772  (f(x) = 1.96232)
h = 0.01: [F(x+h)-F(x)]/h = 1.96569  (f(x) = 1.96232)
h = 0.001: [F(x+h)-F(x)]/h = 1.96266  (f(x) = 1.96232)
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
