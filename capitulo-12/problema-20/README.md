# **PROBLEMA 12.20 · O TAMBOR E O DEGRAU**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 12, Problema 20. Enunciado em paráfrase fiel.

## Enunciado

Calcule o módulo da força horizontal $\mathbf F$, aplicada na altura do eixo $O$ e na direção dele, necessária para que um tambor cilíndrico de massa $M$ e raio $R$ suba um degrau de altura $d < R$ (figura).

## Solução

No limiar de subir, o tambor perde contato com o chão e só toca a quina do degrau. Torques em relação à quina: o braço de $\mathbf F$ (horizontal, na altura do centro) é $R - d$; o do peso é a distância horizontal do centro à quina, $\sqrt{R^2 - (R - d)^2} = \sqrt{d(2R - d)}$:

$$F(R - d) = Mg\sqrt{d(2R - d)} \Rightarrow F = \frac{Mg\sqrt{d(2R - d)}}{R - d}$$

## Resultado

![Resultado](resultado.png)

```text
d = R/2: F/Mg = 1.732
```

## Como rodar

```bash
python solucao.py
```
