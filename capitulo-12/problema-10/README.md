# **PROBLEMA 12.10 · PLANO INCLINADO COM POLIA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 12, Problema 10. Enunciado em paráfrase fiel.

## Enunciado

Um bloco de massa $m$ desliza sem atrito sobre um plano inclinado de ângulo $\theta$, ligado por um fio que passa por uma polia de raio $R$ e massa $M$ a uma massa suspensa $m' > m$. O sistema é solto do repouso. Calcule, por conservação da energia, a velocidade $v$ de $m'$ depois de cair uma altura $h$.

## Solução

$m'$ desce $h$; $m$ sobe $h\sin\theta$; a polia gira com $\omega = v/R$:

$$m'gh - mgh\sin\theta = \tfrac{1}{2}(m + m')v^2 + \tfrac{1}{2}\cdot\tfrac{1}{2}MR^2\frac{v^2}{R^2}$$

$$v^2 = \frac{2gh\,(m' - m\sin\theta)}{m + m' + M/2}$$

## Resultado

![Resultado](resultado.png)

```text
v = 3.2697 m/s; por dinâmica sqrt(2ah) = 3.2697
```

## Como rodar

```bash
python solucao.py
```
