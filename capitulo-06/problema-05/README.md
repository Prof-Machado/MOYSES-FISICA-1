# **PROBLEMA 6.5 · O ESTILINGUE**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 6, Problema 5.

## Enunciado

Um garoto quer atirar um pedregulho de 50 g num passarinho pousado num galho 5 m à sua frente e 2 m acima do seu braço. Usa um estilingue em que cada elástico se estica 1 cm para uma força de 1 N. Ele aponta numa direção a 30° da horizontal. De que distância deve puxar os elásticos para acertar o passarinho?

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

## Como rodar

```bash
python solucao.py
```
