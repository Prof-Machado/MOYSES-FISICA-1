# **PROBLEMA 13.8 · O DESVIO DO FIO DE PRUMO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 13, Problema 8. Enunciado em paráfrase fiel.

## Enunciado

Em que latitude $\lambda$ o ângulo entre a direção do fio de prumo e a direção radial verdadeira (para o centro da Terra) é máximo? Quanto vale esse ângulo máximo?

## Solução

A força centrífuga $m\omega^2R\cos\lambda$ é perpendicular ao eixo; sua componente perpendicular à vertical radial vale $m\omega^2R\cos\lambda\sin\lambda$. Como $\omega^2R \ll g$:

$$\delta \approx \frac{\omega^2R}{g}\sin\lambda\cos\lambda = \frac{\omega^2R}{2g}\sin2\lambda$$

Máximo em $\lambda = 45°$ (N ou S):

$$\delta_{max} = \frac{\omega^2R}{2g} = \frac{(7{,}29\times10^{-5})^2\times6{,}37\times10^6}{2\times9{,}8} = 1{,}7\times10^{-3}\ \text{rad} \approx 0{,}1°$$

## Resultado

![Resultado](resultado.png)

```text
delta max = 0.0990 graus em lambda = 44.8
```

## Como rodar

```bash
python solucao.py
```
