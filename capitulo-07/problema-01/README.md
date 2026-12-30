# **PROBLEMA 7.1 · TRABALHO PARA ARRASTAR O BLOCO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 7, Problema 1.

## Enunciado

Volte ao exemplo, já discutido no capítulo das leis de Newton, de um bloco de peso $P$ arrastado sobre um piso horizontal com atrito cinético $\mu_c$, puxado por uma corda que faz um ângulo $\theta$ com a horizontal. Considere agora o caso particular em que o módulo da força aplicada $\mathbf F$ é o menor possível para manter o bloco deslizando com velocidade constante. Determine o trabalho $W$ realizado por $\mathbf F$ para um deslocamento $l$ do bloco, em termos de $P$, $\theta$, $l$ e $\mu_c$, e discuta o destino desse trabalho.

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

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
