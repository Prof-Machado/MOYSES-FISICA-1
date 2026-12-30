# **PROBLEMA 11.12 · O PÊNDULO CÔNICO PUXADO PELO ORIFÍCIO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 11, Problema 12.

## Enunciado

Uma pequena esfera amarrada à ponta de um fio ideal (sem massa) descreve uma rotação de velocidade escalar constante ao redor de um eixo vertical, mantendo-se a uma distância fixa $d=0{,}5$ m desse eixo, com o fio inclinado de $\theta=30^\circ$ em relação à vertical. O fio atravessa, sem atrito, um pequeno orifício $O$ feito numa placa fixa, por onde é puxado de forma lenta e gradual até se atingir a inclinação $\theta=60^\circ$. (a) Determine quanto de fio foi recolhido através do orifício nesse processo. (b) Determine por qual fator a velocidade de rotação se modificou.

## Solução

Pêndulo cônico de comprimento $L$: $\ \omega^2 = \dfrac{g}{L\cos\theta}$, raio $d = L\sin\theta$. A tração passa pelo eixo e o peso é vertical: o momento angular em torno do eixo, $m\omega d^2$, se conserva.

$$\omega d^2 = \sqrt{g}\,\frac{L^{3/2}\sin^2\theta}{\sqrt{\cos\theta}} = \text{const.}$$

Inicial: $L_1 = 0{,}5/\sin30° = 1$ m. Final ($\theta = 60°$):

$$L_2^{3/2} = L_1^{3/2}\,\frac{\sin^230°/\sqrt{\cos30°}}{\sin^260°/\sqrt{\cos60°}} \Rightarrow L_2 = 0{,}40\ \text{m}$$

**(a)** Foram puxados $1 - 0{,}40 = 0{,}6$ m.

**(b)** A velocidade da bolinha, $v = \omega d$, aumenta por um fator $1{,}44$; a velocidade angular, $\omega_2/\omega_1 = \sqrt{\dfrac{L_1\cos30°}{L_2\cos60°}} = 2{,}08$.

## Resultado

![Resultado](resultado.png)

```text
L2 = 0.4003 m; puxado = 0.600 m; omega2/omega1 = 2.080; v2/v1 = 1.442; l conservado: 0.8410 = 0.8410
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
