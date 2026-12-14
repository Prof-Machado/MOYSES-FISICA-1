# **PROBLEMA 12.18 · A PRECESSÃO DO GIROSCÓPIO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 12, Problema 18. Enunciado em paráfrase fiel.

## Enunciado

Um giroscópio, formado por um disco de 5 cm de raio no centro de uma haste de 10 cm e massa desprezível, gira em torno do eixo a 1500 rpm. É colocado com o eixo horizontal e uma extremidade apoiada num suporte (figura da pág. 271). Calcule a velocidade angular de precessão $\Omega$, em rpm.

## Solução

Torque do peso: $Mg\,l$ com $l = 5$ cm; momento angular $I\omega = \tfrac{1}{2}MR^2\omega$:

$$\Omega = \frac{Mgl}{\frac{1}{2}MR^2\omega} = \frac{2gl}{R^2\omega} = \frac{2\times9{,}8\times0{,}05}{0{,}05^2\times157{,}1} = 2{,}50\ \text{rad/s} = 23{,}8\ \text{rpm}$$

## Resultado

![Resultado](resultado.png)

```text
omega = 157.08 rad/s; Omega = 2.496 rad/s = 23.8 rpm
```

## Como rodar

```bash
python solucao.py
```
