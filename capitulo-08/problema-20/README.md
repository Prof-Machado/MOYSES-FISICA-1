# **PROBLEMA 8.20 · A INÉRCIA DA ENERGIA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 8, Problema 20.

## Enunciado

Considere uma nave espacial em formato de cilindro, com massa $M$ e comprimento $L$, flutuando livremente no vácuo, cujo CM (localizado no ponto médio do cilindro) coincide com a origem de um eixo $Ox$ orientado ao longo de seu comprimento. (a) Em $t=0$, um astronauta dispara, a partir da parede esquerda, uma bala de massa $m\ll M$ com velocidade $v$ ao longo do eixo, que viaja até a parede direita e lá se encrava. Determine a velocidade de recuo $V$ da nave. (b) Determine o recuo total $\Delta X$ da nave até o instante em que a bala atinge a parede direita, expressando o resultado em termos do momento $p=mv$ da bala (sem a massa $m$ aparecer isoladamente). (c) Determine o deslocamento $\Delta x$ sofrido pelo CM do conjunto nave+bala, em consequência da transferência da massa $m$ de uma extremidade a outra da nave. (d) Mostre que $\Delta X+\Delta x=0$ e explique por que essa relação é necessária. (e) Repita o item (b) para o caso em que, em vez de uma bala, o astronauta dispara um pulso de laser de energia $E$, absorvido na parede direita, sabendo que a radiação eletromagnética transporta momento $p=E/c$. (f) A partir de (c) e (d), mostre que a toda energia $E$ transferida corresponde necessariamente uma massa inercial efetiva $m$, satisfazendo $E=mc^2$.

## Solução

**(a)** $\ MV + mv = 0 \Rightarrow V = -\dfrac{mv}{M}$

**(b)** A bala leva o tempo $L/v$ para atravessar a nave:

$$\Delta X = V\frac{L}{v} = -\frac{mL}{M} = -\frac{pL}{Mv}$$

**(c)** A massa $m$ passa de $-L/2$ para $+L/2$ em relação à nave: $\ \Delta x = \dfrac{mL}{M}$

**(d)** $\Delta X + \Delta x = 0$: só houve forças internas, e o CM do sistema isolado não pode se deslocar.

**(e)** $p = E/c$ e $v = c$:

$$\Delta X = -\frac{EL}{Mc^2}$$

**(f)** Para que o CM continue parado, o deslocamento (c) tem de compensar (e): a energia levada de uma ponta à outra se comporta como uma massa

$$\frac{mL}{M} = \frac{EL}{Mc^2} \Rightarrow E = mc^2$$

## Resultado

![Resultado](resultado.png)

```text
V = -4.00e-03 m/s; dX = -1.00e-04 m; dx = 1.00e-04 m; soma = 0.0e+00
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
