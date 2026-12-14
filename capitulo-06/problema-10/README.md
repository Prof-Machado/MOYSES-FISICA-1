# **PROBLEMA 6.10 · O CABO QUE ESCORREGA DA POLIA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 6, Problema 10. Enunciado em paráfrase fiel.

## Enunciado

Um cabo uniforme, de massa $M$ e comprimento $L$, está equilibrado sobre uma pequena polia de massa desprezível, com metade do cabo pendente de cada lado. Por um pequeno desequilíbrio, o cabo começa a deslizar para um dos lados, com atrito desprezível. Com que velocidade o cabo está se movendo quando sua outra extremidade deixa a polia?

## Solução

Centro de massa, medido abaixo da polia:

- início: cada metade tem o centro a $L/4$: $\ z_i = L/4$;
- fim: o cabo inteiro pende de um lado: $\ z_f = L/2$.

O centro de massa desce $L/4$:

$$\tfrac12Mv^2 = Mg\,\frac L4 \Rightarrow v = \sqrt{\frac{gL}{2}}$$

## Resultado

![Resultado](resultado.png)

```text
exemplo L = 2.0 m: v = 3.130 m/s
```

## Como rodar

```bash
python solucao.py
```
