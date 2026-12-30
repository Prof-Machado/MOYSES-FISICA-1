# **PROBLEMA 11.6 · O POTENCIAL EFETIVO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 11, Problema 6.

## Enunciado

Uma partícula de massa $m$ se desloca sob a ação de uma força central derivada da energia potencial $U(r)$, sendo $r$ a distância ao centro de forças $O$; nesse tipo de movimento, o módulo $l$ do momento angular em relação a $O$ permanece constante. Descreva a posição por coordenadas polares $(r,\theta)$. (a) Obtenha as componentes polares $v_r$ e $v_\theta$ da velocidade e mostre que $l = m\,r\,v_\theta$. (b) Prove que a energia mecânica total admite a forma $E = \tfrac12 m v_r^2 + V_{ef}(r)$, onde $V_{ef}(r) = U(r) + l^2/(2mr^2)$ é chamado potencial efetivo (o termo adicional é o "potencial centrífugo"). (c) Esboce o gráfico de $V_{ef}(r)$ para o caso em que $U(r)$ descreve a atração gravitacional exercida por uma massa fixa $M\gg m$ situada em $O$.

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

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
