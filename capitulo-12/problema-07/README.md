# **PROBLEMA 12.7 · A BALA NO TAMPO GIRATÓRIO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 12, Problema 7.

## Enunciado

O tampo de uma mesa de bar é um disco maciço de madeira (massa $M$, raio $R$) que gira livremente, com atrito desprezível, em torno do eixo vertical que passa pelo seu centro. Um projétil de massa $m$ (com $m \ll M$) é disparado horizontalmente, com velocidade $v$, por um convidado desatento, e vai se cravar na borda externa do disco, tangencialmente ao seu contorno. (a) Obtenha a velocidade angular final do conjunto após o impacto. (b) Calcule a fração da energia cinética inicial que se dissipa nesse choque.

## Solução

**(a)** Momento angular em torno do eixo: $\ mvR = \left(\tfrac{1}{2}MR^2 + mR^2\right)\omega$

$$\omega \approx \frac{2mv}{MR}\qquad(m \ll M)$$

**(b)** $K_f = \tfrac{1}{2}\cdot\tfrac{1}{2}MR^2\,\omega^2 = \dfrac{m^2v^2}{M}$, contra $K_i = \tfrac{1}{2}mv^2$:

$$\frac{K_f}{K_i} = \frac{2m}{M} \Rightarrow \text{fração perdida} = 1 - \frac{2m}{M}$$

praticamente toda a energia vira calor e deformação.

## Resultado

![Resultado](resultado.png)

```text
omega = 2.9880 (aprox 3.0000); perdida = 0.99602 (aprox 0.99600)
```

## Dossiê completo (LaTeX)

Derivação completa, em formato acadêmico: [SOLUÇÃO/solucao.tex](SOLUÇÃO/solucao.tex) · [SOLUÇÃO/solucao.pdf](SOLUÇÃO/solucao.pdf)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
