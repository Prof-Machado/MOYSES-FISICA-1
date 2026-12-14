# **PROBLEMA 11.6 · O POTENCIAL EFETIVO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 11, Problema 6. Enunciado em paráfrase fiel.

## Enunciado

Uma partícula de massa $m$ move-se num campo de forças centrais com energia potencial $U(r)$; o momento angular $l = \lvert\mathbf l\rvert$ em relação ao centro $O$ se conserva. Sejam $(r, \theta)$ as coordenadas polares. (a) Mostre que as componentes polares da velocidade são $v_r = dr/dt$ e $v_\theta = r\,d\theta/dt$, e que $l = mrv_\theta$. (b) Mostre que a energia total é $E = \tfrac{1}{2}mv_r^2 + V_{ef}(r)$, com $V_{ef} = U(r) + l^2/2mr^2$ (potencial efetivo; o termo $l^2/2mr^2$ é o "potencial centrífugo"). (c) Esboce $V_{ef}(r)$ para a atração gravitacional por uma massa $M \gg m$ fixa em $O$.

## Solução

**(a)** $\mathbf r = r\,\hat{\mathbf r}$ e $d\hat{\mathbf r}/dt = \dot\theta\,\hat{\boldsymbol\theta}$:

$$\mathbf v = \dot r\,\hat{\mathbf r} + r\dot\theta\,\hat{\boldsymbol\theta} \Rightarrow v_r = \frac{dr}{dt},\quad v_\theta = r\frac{d\theta}{dt}$$

$$\mathbf l = m\,\mathbf r\times\mathbf v = m\,r\,v_\theta\,(\hat{\mathbf r}\times\hat{\boldsymbol\theta}) \Rightarrow l = mrv_\theta$$

**(b)** $$E = \tfrac{1}{2}m(v_r^2 + v_\theta^2) + U = \tfrac{1}{2}mv_r^2 + \underbrace{U(r) + \frac{l^2}{2mr^2}}_{V_{ef}(r)}$$

**(c)** Gravidade: $\ V_{ef} = -\dfrac{GMm}{r} + \dfrac{l^2}{2mr^2}$: repulsivo ($+\infty$) perto de $O$, tem um mínimo e tende a zero por baixo para $r \to \infty$ (gráfico).

## Resultado

![Resultado](resultado.png)

```text
mínimo de V_ef em r = 1.00 (esperado 1,00), V = -0.500
```

## Como rodar

```bash
python solucao.py
```
