# **PROBLEMA 12.16 · O IOIÔ PUXADO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 12, Problema 16. Enunciado em paráfrase fiel.

## Enunciado

Um ioiô de massa $M$, raio interno $r$, raio externo $R$ e momento de inércia $I_{CM}$ é puxado pelo fio enrolado no eixo central, rolando sem deslizar sobre uma mesa horizontal, por uma força $\mathbf F$ que faz ângulo $\varphi$ com a horizontal (o fio sai por baixo do eixo; figura). (a) Que condição deve satisfazer $F$ para o ioiô continuar em contato com a mesa? (b) Calcule a aceleração angular $\alpha$. (c) Mostre que existe um ângulo crítico $\varphi_0$ tal que, conforme $\varphi$ seja maior ou menor, o fio se desenrola ou enrola e o ioiô avança ou recua. O que acontece para $\varphi = \varphi_0$?

## Solução

**(a)** A normal deve ser positiva: $\ F\sin\varphi < Mg \Rightarrow F < \dfrac{Mg}{\sin\varphi}$

**(b)** Torques em relação ao ponto de contato $P$ (eixo instantâneo), com momento de inércia $I_{CM} + MR^2$. A linha do fio passa a uma distância $R\cos\varphi - r$ de $P$:

$$\alpha = \frac{F\,(r - R\cos\varphi)}{I_{CM} + MR^2}$$

($\alpha > 0$ = giro no sentido em que o ioiô recua.)

**(c)** $\alpha$ muda de sinal em $\ \cos\varphi_0 = r/R$ (a linha do fio passa pelo contato):

- $\varphi < \varphi_0$: o ioiô **avança** (rola na direção do puxão) e o fio **se enrola**;
- $\varphi > \varphi_0$: o ioiô **recua** e o fio **se desenrola**;
- $\varphi = \varphi_0$: torque nulo em relação a $P$; o ioiô **fica em equilíbrio** (o atrito basta para segurá-lo).

> **Resposta do livro:** o livro diz que o fio "se desenrola" nos dois casos; para $\varphi < \varphi_0$ o ioiô rola em direção a quem puxa e o eixo recolhe o fio (enrola).

## Resultado

![Resultado](resultado.png)

```text
phi0 = 70.53 graus; alfa(0) = -37.04; alfa(80) = 8.87 rad/s²
```

## Como rodar

```bash
python solucao.py
```
