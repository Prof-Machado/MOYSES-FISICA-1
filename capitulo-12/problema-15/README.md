# **PROBLEMA 12.15 · BOLA ROLANDO SOBRE O DOMO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 12, Problema 15. Enunciado em paráfrase fiel.

## Enunciado

Uma bola homogênea de raio $r$ rola sem deslizar desde o topo de um domo hemisférico de raio $R$. (a) Depois de percorrer que ângulo $\theta$ em relação à vertical a bola deixa a superfície? (b) Com que velocidade $v$?

## Solução

O centro da bola anda num círculo de raio $R + r$. Energia (esfera: $K = \tfrac{7}{10}mv^2$):

$$mg(R + r)(1 - \cos\theta) = \tfrac{7}{10}mv^2$$

Deixa a superfície quando a normal se anula: $\ mg\cos\theta = \dfrac{mv^2}{R + r}$.

$$\cos\theta = \tfrac{10}{7}(1 - \cos\theta) \Rightarrow \cos\theta = \frac{10}{17},\quad \theta \approx 54°$$

$$v^2 = \frac{10}{17}\,g\,(R + r)$$

## Resultado

![Resultado](resultado.png)

```text
theta = 54.0 graus; v²/g(R+r) = 0.5882; partícula sem rolar: 48.2 graus
```

## Como rodar

```bash
python solucao.py
```
