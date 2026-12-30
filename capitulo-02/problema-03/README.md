# **PROBLEMA 2.3 · VELOCIDADE MÉDIA EM TRÊS TRECHOS**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 2, Problema 3.

## Enunciado

Um motorista percorre três trechos de 10 km cada: o primeiro a 40 km/h, o segundo a 80 km/h e o último a 30 km/h. Determine a velocidade média de toda a viagem e confronte esse resultado com a simples média aritmética das três velocidades.

## Solução

A velocidade média é a distância total dividida pelo tempo total:

$$\bar v = \frac{\sum d_i}{\sum d_i/v_i} = \frac{30}{\tfrac{10}{40}+\tfrac{10}{80}+\tfrac{10}{30}} = \frac{30}{0{,}708} \approx 42{,}4\ \text{km/h}$$

Média aritmética: $(40+80+30)/3 = 50$ km/h, maior que $\bar v$. Os trechos lentos duram mais tempo e pesam mais na média.

## Resultado

![Resultado](resultado.png)

```text
tempos (h) = [0.25, 0.125, 0.333], total = 0.708 h
velocidade média = 42.4 km/h; média aritmética = 50 km/h
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
