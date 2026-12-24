# **PROBLEMA 9.2 · O MODELO CORPUSCULAR DA LUZ**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 9, Problema 2.

## Enunciado

Na teoria corpuscular da luz (século 17), um feixe de luz seria formado por corpúsculos muito pequenos e rápidos. A reflexão num espelho seria uma colisão elástica dos corpúsculos com uma parede impenetrável. Ao atravessar a superfície entre dois meios transparentes (ar e água, por exemplo), o corpúsculo sofreria uma força impulsiva normal à superfície, seguindo depois livre de forças. Sejam $\theta_1$, $\theta_1'$ e $\theta_2$ os ângulos de incidência, reflexão e refração. Mostre que o modelo explica as leis da reflexão e da refração (raios no plano de incidência, $\theta_1' = \theta_1$, $\sin\theta_1/\sin\theta_2 = n_{12}$) e calcule $n_{12}$ em função das velocidades $v_1$ e $v_2$ dos corpúsculos nos dois meios. A velocidade seria maior no ar ou na água?

## Solução

A força impulsiva é **normal** à superfície: a componente tangencial do momento não muda, e não surge componente fora do plano formado pela normal e pela velocidade incidente. Os raios ficam no plano de incidência.

**Reflexão** (elástica, parede fixa): a componente normal só troca de sinal e o módulo se mantém, logo $\theta_1' = \theta_1$.

**Refração:** conservação da componente tangencial:

$$v_1\sin\theta_1 = v_2\sin\theta_2 \Rightarrow n_{12} = \frac{\sin\theta_1}{\sin\theta_2} = \frac{v_2}{v_1}$$

Do ar para a água $n_{12} \approx 1{,}33 > 1$, então o modelo exigiria $v_2 > v_1$: **maior na água**. A medida de Foucault (1850) mostrou o contrário, e o modelo foi abandonado.

## Resultado

![Resultado](resultado.png)

```text
theta2 = 28.90 graus; sin t1/sin t2 = 1.330 = v2/v1 = 1.330
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```
