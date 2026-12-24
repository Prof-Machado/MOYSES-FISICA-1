# **PROBLEMA 7.1 · TRABALHO PARA ARRASTAR O BLOCO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 7, Problema 1.

## Enunciado

No Exemplo 1 da Seç. 5.3 (bloco de peso $P$ puxado sobre um plano horizontal com atrito por uma corda que faz ângulo $\theta$ com o plano), considere a situação em que $|\mathbf F|$ tem o valor mínimo necessário para manter o bloco deslizando com velocidade constante. Para um deslocamento $l$ do bloco, exprima o trabalho $W$ realizado pela força $\mathbf F$ em função de $P$, $\theta$, $l$ e do coeficiente $\mu_c$. Que acontece com esse trabalho?

## Solução

Velocidade constante: $\ N = P - F\sin\theta$ e $\ F\cos\theta = \mu_cN = \mu_c(P - F\sin\theta)$:

$$F = \frac{\mu_cP}{\cos\theta + \mu_c\sin\theta}$$

$$W = Fl\cos\theta = \frac{\mu_cPl}{1 + \mu_c\tan\theta}$$

A energia cinética não muda, então $W$ é exatamente igual ao trabalho (negativo) do atrito: **todo o trabalho de F é dissipado** pelo atrito, virando calor.

## Resultado

![Resultado](resultado.png)

```text
F = 37.197 N; W = 67.424 J; fórmula = 67.424; atrito mu*N*l = 67.424 J
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```
