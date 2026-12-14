# **PROBLEMA 12.14 · A RODA QUE SOBE A RAMPA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 12, Problema 14. Enunciado em paráfrase fiel.

## Enunciado

Uma roda cilíndrica homogênea de raio $R$ e massa $M$ rola sem deslizar sobre um plano horizontal com velocidade $v$ e sobe um plano inclinado de ângulo $\theta$, continuando a rolar sem deslizar. Até que altura $h$ (acima do chão) o centro da roda subirá?

## Solução

Energia cinética de rolamento: $\ \tfrac{1}{2}Mv^2 + \tfrac{1}{2}\cdot\tfrac{1}{2}MR^2\dfrac{v^2}{R^2} = \tfrac{3}{4}Mv^2$. Rolando sem deslizar não há dissipação:

$$\tfrac{3}{4}Mv^2 = Mg\,(h - R) \Rightarrow h = R + \frac{3v^2}{4g}$$

(independente de $\theta$).

## Resultado

![Resultado](resultado.png)

```text
h = 1.524 m (centro sobe 1.224 m)
```

## Como rodar

```bash
python solucao.py
```
