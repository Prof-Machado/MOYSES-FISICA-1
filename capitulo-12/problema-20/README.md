# **PROBLEMA 12.20 · O TAMBOR E O DEGRAU**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 12, Problema 20.

## Enunciado

Determine a intensidade da força horizontal $F$, dirigida ao eixo central $O$, exigida para que um tambor cilíndrico (massa $M$, raio $R$) consiga vencer um degrau cuja altura $d$ é menor que $R$.

## Solução

No limiar de subir, o tambor perde contato com o chão e só toca a quina do degrau. Torques em relação à quina: o braço de $\mathbf F$ (horizontal, na altura do centro) é $R - d$; o do peso é a distância horizontal do centro à quina, $\sqrt{R^2 - (R - d)^2} = \sqrt{d(2R - d)}$:

$$F(R - d) = Mg\sqrt{d(2R - d)} \Rightarrow F = \frac{Mg\sqrt{d(2R - d)}}{R - d}$$

## Resultado

![Resultado](resultado.png)

```text
d = R/2: F/Mg = 1.732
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
