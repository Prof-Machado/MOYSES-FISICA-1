# **PROBLEMA 6.13 · BLOCO CONTRA A MOLA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 6, Problema 13.

## Enunciado

Deslizando por uma mesa horizontal onde atuam coeficientes de atrito 0,5 (cinético) e 0,6 (estático), um bloco de 5 kg vem a colidir com uma mola (massa desprezível, $k = 250$ N/m) que inicialmente não está nem esticada nem comprimida. No instante do choque, a rapidez do bloco é de 1 m/s. (a) Até onde a mola chega a se deformar? (b) Descreva o que ocorre ao bloco logo após esse ponto de deformação máxima. (c) Qual fração da energia cinética original acaba perdida para o atrito ao longo de todo o processo?

## Solução

**(a)** $\ \tfrac12mv^2 = \tfrac12kx^2 + \mu_c mgx \Rightarrow 2{,}5 = 125x^2 + 24{,}5x$
$$x = 0{,}074\ \text{m} = 7{,}4\ \text{cm}$$

**(b)** A mola empurra com $kx = 18{,}5$ N, menos que o atrito estático máximo $\mu_e mg = 29{,}4$ N: o bloco **fica parado**, com a mola comprimida.

**(c)** Dissipado: $\mu_c mgx = 24{,}5(0{,}074) = 1{,}82$ J de 2,5 J, isto é, **73%** (os 27% restantes ficam guardados na mola).

## Resultado

![Resultado](resultado.png)

```text
(a) x = 7.41 cm; (b) kx = 18.5 N < 29.4 N; (c) 1.814 J de 2.5 J = 72.6%
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
