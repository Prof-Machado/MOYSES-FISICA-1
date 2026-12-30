# **PROBLEMA 9.2 · O MODELO CORPUSCULAR DA LUZ**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 9, Problema 2.

## Enunciado

No século XVII, a teoria corpuscular da luz supunha um feixe luminoso composto por corpúsculos diminutos deslocando-se a grande velocidade. Segundo essa ideia, a reflexão num espelho equivaleria a uma colisão elástica desses corpúsculos com uma barreira intransponível; já ao cruzar a fronteira entre dois meios transparentes distintos (por exemplo ar e água), cada corpúsculo sofreria uma força impulsiva perpendicular a essa fronteira, retomando depois um movimento livre de qualquer força. Designando por $\theta_1$, $\theta_1'$ e $\theta_2$, respectivamente, os ângulos de incidência, de reflexão e de refração, mostre que tal modelo reproduz as leis ópticas correspondentes — com os raios contidos no plano de incidência, $\theta_1' = \theta_1$ e $\sin\theta_1/\sin\theta_2 = n_{12}$ — e obtenha, a partir das velocidades $v_1$ e $v_2$ que os corpúsculos teriam em cada meio, a expressão para o índice relativo $n_{12}$ do segundo meio frente ao primeiro. Segundo esse modelo, os corpúsculos se deslocariam mais depressa no ar ou na água?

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

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
