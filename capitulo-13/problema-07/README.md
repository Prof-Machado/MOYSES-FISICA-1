# **PROBLEMA 13.7 · A SUPERFÍCIE DA ÁGUA NO BALDE GIRANTE**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 13, Problema 7. Enunciado em paráfrase fiel.

## Enunciado

Um balde cilíndrico com água gira com velocidade angular $\omega$ em torno de um eixo vertical; atingido o equilíbrio, a água gira junto com o balde. Usando que um fluido em equilíbrio não suporta forças tangenciais à superfície (no referencial do balde a força em cada ponto da superfície é normal a ela), prove que a superfície é um paraboloide de revolução e ache sua equação, com origem onde a superfície corta o eixo $Oz$.

## Solução

No referencial do balde, um elemento de água à distância $\rho$ do eixo sente $-mg\,\hat z$ e a força centrífuga $m\omega^2\rho\,\hat\rho$. A superfície $z(\rho)$ é perpendicular à resultante:

$$\frac{dz}{d\rho} = \frac{\omega^2\rho}{g} \Rightarrow z = \frac{\omega^2\rho^2}{2g}$$

Girada em torno de $Oz$, essa parábola gera um paraboloide de revolução.

## Resultado

![Resultado](resultado.png)

```text
omega = 8.0 rad/s: desnível borda-centro = 7.35 cm
```

## Como rodar

```bash
python solucao.py
```
