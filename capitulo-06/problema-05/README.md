# **PROBLEMA 6.5 · O ESTILINGUE**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 6, Problema 5.

## Enunciado

Mirando um passarinho pousado 5 m adiante e 2 m acima da altura de seu braço, um garoto prepara um estilingue cujos elásticos se alongam 1 cm para cada newton de força aplicada. Ele vai disparar um pedregulho de 50 g segundo uma direção que forma 30° com a horizontal. Quanto ele precisa esticar os elásticos para que o projétil atinja exatamente o passarinho?

## Solução

**Velocidade necessária** para passar por $(5;\ 2)$ m com 30°:

$$2 = 5\tan30^\circ - \frac{9{,}8(5)^2}{2v_0^2\cos^2 30^\circ} \Rightarrow v_0^2 = \frac{163{,}3}{0{,}887} = 184 \Rightarrow v_0 = 13{,}6\ \text{m/s}$$

**Estilingue:** dois elásticos lado a lado, cada um com $k = 1$ N/cm $= 100$ N/m: $k_{tot} = 200$ N/m. A energia elástica vira cinética:

$$\tfrac12k_{tot}x^2 = \tfrac12mv_0^2 \Rightarrow x = v_0\sqrt{\frac{m}{k_{tot}}} = 13{,}6\sqrt{\frac{0{,}05}{200}} = 0{,}215\ \text{m} \approx 21{,}5\ \text{cm}$$

## Resultado

![Resultado](resultado.png)

```text
v0 = 13.57 m/s; x = 21.5 cm
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
