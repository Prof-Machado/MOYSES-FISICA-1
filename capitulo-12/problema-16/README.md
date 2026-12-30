# **PROBLEMA 12.16 · O IOIÔ PUXADO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 12, Problema 16.

## Enunciado

Um brinquedo do tipo ioiô — massa $M$, raio do eixo $r$, raio externo $R$, momento de inércia $I_{CM}$ em torno do seu centro — está apoiado sobre uma mesa horizontal e se desloca sempre rolando sem escorregar. Ele é arrastado por um barbante enrolado no seu eixo central, puxado com uma força de módulo $F$ que forma um ângulo $\varphi$ com a mesa (o barbante sai por baixo do eixo). (a) Qual condição $F$ deve obedecer para que o ioiô não se levante da mesa? (b) Obtenha a aceleração angular $\alpha$ do ioiô em função de $\varphi$. (c) Mostre que há um ângulo particular $\varphi_0$ que separa dois comportamentos — para um lado o barbante se solta e o ioiô avança, para o outro o barbante se recolhe e o ioiô recua — e diga o que ocorre exatamente quando $\varphi = \varphi_0$.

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

## Dossiê completo (LaTeX)

- [solucao.pdf](SOLUÇÃO/solucao.pdf)
- [solucao.tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
