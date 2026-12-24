# **PROBLEMA 5.18 · SOBRELEVAÇÃO DO TRILHO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 5, Problema 18.

## Enunciado

Um trem atravessa uma curva de raio de curvatura 100 m a 30 km/h. A distância entre os trilhos é de 1 m. De que altura é preciso levantar o trilho externo para minimizar a pressão que o trem exerce sobre ele ao passar pela curva?

## Solução

A pressão lateral no trilho externo é mínima (nula) quando a normal, inclinada de $\theta$, sozinha dá a força centrípeta:

$$\tan\theta = \frac{v^2}{Rg} = \frac{8{,}33^2}{100\times9{,}8} = 0{,}0709$$

$$h = d\sin\theta = 1\times0{,}0707 \approx 7{,}1\ \text{cm}$$

## Resultado

![Resultado](resultado.png)

```text
tan = 0.0709; h = 7.07 cm
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```
