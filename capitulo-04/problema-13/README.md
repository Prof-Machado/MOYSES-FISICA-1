# **PROBLEMA 4.13 · PÊNDULO NO DISPOSITIVO GIRATÓRIO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 4, Problema 13.

## Enunciado

O dispositivo da figura gira em torno do eixo vertical com velocidade angular $\omega$. Um braço horizontal de comprimento $d$ sai do eixo, e da sua ponta pende um fio de comprimento $l$ com uma bolinha de massa $m$. (a) Qual deve ser $\omega$ para que o fio faça um ângulo $\theta$ com a vertical? (b) Qual é a tensão $T$ no fio nessa situação?

## Solução

A bolinha descreve um círculo horizontal de raio $r = d + l\sin\theta$.

$$\text{vertical: } T\cos\theta = mg,\qquad \text{horizontal: } T\sin\theta = m\omega^2(d + l\sin\theta)$$

**(a)** Dividindo: $$\omega = \sqrt{\frac{g\tan\theta}{d + l\sin\theta}}$$

**(b)** $$T = \frac{mg}{\cos\theta}$$

## Resultado

![Resultado](resultado.png)

```text
exemplo: omega = 5.319 rad/s, T = 0.5658 N
conferência: T sen(theta) = 0.28290 = m w² r = 0.28290
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```
