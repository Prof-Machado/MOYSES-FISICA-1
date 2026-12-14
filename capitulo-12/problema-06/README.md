# **PROBLEMA 12.6 · A PORTA EMPURRADA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 12, Problema 6. Enunciado em paráfrase fiel.

## Enunciado

Uma porta de 15 kg e 70 cm de largura, em dobradiças bem azeitadas, está aberta de 90°. Ela leva um empurrão na beirada aberta, com impacto equivalente ao de uma massa de 1 kg a 2,5 m/s. Quanto tempo leva para fechar?

## Solução

Momento de inércia em torno das dobradiças: $\ I = \tfrac{1}{3}Mw^2 = \tfrac{1}{3}\times15\times0{,}7^2 = 2{,}45$ kg·m².

Impulso angular do empurrão: $\ L = 1\times2{,}5\times0{,}7 = 1{,}75$ kg·m²/s

$$\omega = \frac{L}{I} = 0{,}714\ \text{rad/s},\qquad t = \frac{\pi/2}{\omega} = 2{,}2\ \text{s}$$

## Resultado

![Resultado](resultado.png)

```text
I = 2.450; omega = 0.7143 rad/s; t = 2.20 s
```

## Como rodar

```bash
python solucao.py
```
