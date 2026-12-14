# **PROBLEMA 13.9 · CORIOLIS NUMA MASSA DE AR**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 13, Problema 9. Enunciado em paráfrase fiel.

## Enunciado

Para uma massa de ar girando em torno de um centro à latitude $\lambda$, com velocidade horizontal $v'$, mostre que a componente horizontal da força de Coriolis atua como força centrípeta. Com $\lambda = 45°$: (a) calcule a componente horizontal da força de Coriolis sobre 1 m³ de ar com $v' = 45$ km/h (densidade do ar 1,29 kg/m³); (b) estime o raio de curvatura do movimento circular associado.

## Solução

A componente horizontal de $-2m\boldsymbol\omega\times\mathbf v'$, para $\mathbf v'$ horizontal, vale $2m\omega\sin\lambda\,v'$ e é **perpendicular** a $\mathbf v'$ (à direita no hemisfério norte): com módulo constante, faz o papel de força centrípeta.

**(a)** $m = 1{,}29$ kg, $v' = 12{,}5$ m/s:

$$F = 2m\omega v'\sin\lambda = 2\times1{,}29\times7{,}29\times10^{-5}\times12{,}5\times0{,}707 = 1{,}7\times10^{-3}\ \text{N}$$

**(b)** $\dfrac{mv'^2}{r} = F \Rightarrow r = \dfrac{v'}{2\omega\sin\lambda} = 1{,}2\times10^5\ \text{m} \approx 120$ km

## Resultado

![Resultado](resultado.png)

```text
F = 1.662e-03 N; r = 121 km
```

## Como rodar

```bash
python solucao.py
```
