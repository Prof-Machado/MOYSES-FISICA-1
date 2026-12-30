# **PROBLEMA 1.15 · O MÉTODO DE ARISTARCO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 1, Problema 15.

## Enunciado

Por volta do século III a.C., Aristarco de Samos, astrônomo grego, desenvolveu um método geométrico para estimar a relação $d_S/d_L$ entre as distâncias da Terra ao Sol e da Terra à Lua, respectivamente $d_S$ e $d_L$. O método consiste em medir o ângulo $\theta$ formado entre as direções Terra–Lua e Terra–Sol no instante em que a Lua se encontra em quarto (meio iluminada), quando o ângulo Terra–Lua–Sol é reto. Aristarco mediu $\theta = 87^\circ$. (a) Calcule a razão $d_S/d_L$ que se obtém a partir dessa medida. (b) O valor hoje aceito é $d_S/d_L \approx 389$; a partir dele, obtenha qual teria sido o ângulo $\theta$ correto e comente por que o método de Aristarco tinha limitações práticas.

## Solução

Com a Lua meio cheia, o triângulo Terra–Lua–Sol é retângulo na Lua, e $d_S$ é a hipotenusa:

$$\cos\theta = \frac{d_L}{d_S}\quad\Rightarrow\quad \frac{d_S}{d_L} = \frac{1}{\cos\theta}$$

**(a)** $$\frac{d_S}{d_L} = \frac{1}{\cos 87^\circ} \approx 19{,}1$$

**(b)** $$\theta = \arccos\frac{1}{389} \approx 89{,}85^\circ$$

**Crítica:** perto de 90° a função $1/\cos\theta$ explode (gráfico). Um erro de só 3° no ângulo, ou um erro pequeno no instante exato da meia-lua, muda a razão por um fator 20. O método é correto em geometria, mas impraticável com a precisão de medida da época.

## Resultado

![Resultado](resultado.png)

```text
(a) dS/dL = 19.1
(b) theta real = 89.85 graus
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
