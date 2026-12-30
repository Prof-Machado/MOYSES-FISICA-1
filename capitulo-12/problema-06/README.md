# **PROBLEMA 12.6 · A PORTA EMPURRADA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 12, Problema 6.

## Enunciado

Uma porta de massa 15 kg e largura 70 cm gira sobre dobradiças praticamente sem atrito; ela se encontra totalmente aberta, a 90°, com a folha perpendicular à parede onde fica o batente. Na extremidade livre, ela recebe uma pancada cujo efeito equivale ao choque de um corpo de 1 kg deslocando-se a 2,5 m/s. Determine quanto tempo essa porta demora até se fechar por completo.

## Solução

Momento de inércia em torno das dobradiças: $\ I = \tfrac{1}{3}Mw^2 = \tfrac{1}{3}\times15\times0{,}7^2 = 2{,}45$ kg·m².

Impulso angular do empurrão: $\ L = 1\times2{,}5\times0{,}7 = 1{,}75$ kg·m²/s

$$\omega = \frac{L}{I} = 0{,}714\ \text{rad/s},\qquad t = \frac{\pi/2}{\omega} = 2{,}2\ \text{s}$$

## Resultado

![Resultado](resultado.png)

```text
I = 2.450; omega = 0.7143 rad/s; t = 2.20 s
```

## Dossiê completo (LaTeX)

Derivação completa, em formato acadêmico: [SOLUÇÃO/solucao.tex](SOLUÇÃO/solucao.tex) · [SOLUÇÃO/solucao.pdf](SOLUÇÃO/solucao.pdf)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
