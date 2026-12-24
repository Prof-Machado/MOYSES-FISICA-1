# **PROBLEMA 8.20 · A INÉRCIA DA ENERGIA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 8, Problema 20.

## Enunciado

Uma nave espacial cilíndrica, de massa $M$ e comprimento $L$, flutua no espaço com o CM (no ponto médio) na origem, $Ox$ ao longo do eixo. (a) Em $t = 0$ um astronauta dispara uma bala de massa $m \ll M$ e velocidade $v$ ao longo do eixo, da parede esquerda até a direita, onde fica encravada. Calcule a velocidade $V$ de recuo da nave. (b) Calcule o recuo total $\Delta X$ da nave até a bala atingir a parede direita, em função do momento $p$ da bala (eliminando $m$). (c) Calcule o deslocamento $\Delta x$ do CM devido à transferência da massa $m$ da extremidade esquerda para a direita. (d) Mostre que $\Delta X + \Delta x = 0$ e explique por que isso tinha de valer. (e) Se em vez da bala o astronauta dispara um pulso de laser de energia $E$, absorvido na parede direita, e a radiação transporta momento $p = E/c$, exprima (b) em termos de $E$ e $c$. (f) Usando (c) e (d), conclua que a qualquer energia $E$ deve estar associada uma massa inercial $m$ com $E = mc^2$.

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

## Como rodar

```bash
python solucao.py
```
