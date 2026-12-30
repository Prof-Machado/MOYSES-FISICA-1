# **PROBLEMA 9.8 · A BALA QUE ATRAVESSA O PÊNDULO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 9, Problema 8.

## Enunciado

Um projétil de 5 g atinge a 400 m/s um pêndulo balístico de 2 kg, atravessando-o e saindo do outro lado a 100 m/s. Obtenha a altura alcançada pelo pêndulo, ignorando seu deslocamento durante o breve intervalo em que o projétil o atravessa, e discuta se essa simplificação é razoável.

## Solução

Momento na travessia: $\ 0{,}005\times(400 - 100) = 2\,V \Rightarrow V = 0{,}75$ m/s

$$h = \frac{V^2}{2g} = \frac{0{,}75^2}{2\times9{,}8} = 2{,}9\ \text{cm}$$

**Validade.** Com um bloco de alguns centímetros de espessura e velocidade média da bala ~250 m/s, a travessia dura ~$10^{-4}$ s. O período de um pêndulo de 1 m é ~2 s: nesse intervalo o pêndulo praticamente não se move, e a aproximação é ótima.

## Resultado

![Resultado](resultado.png)

```text
V = 0.750 m/s; h = 2.87 cm; travessia de 3 cm ~ 1.2e-04 s
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
