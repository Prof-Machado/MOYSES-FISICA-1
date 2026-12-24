# **PROBLEMA 1.15 · O MÉTODO DE ARISTARCO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 1, Problema 15.

## Enunciado

No século III a.C., Aristarco de Samos estimou a razão $d_S/d_L$ entre a distância $d_S$ da Terra ao Sol e a distância $d_L$ da Terra à Lua medindo o ângulo $\theta$ entre as direções em que a Lua e o Sol são vistos da Terra quando a Lua está exatamente "meio cheia" (metade do disco iluminado; nesse instante o ângulo Terra–Lua–Sol é reto). O valor que obteve foi $\theta = 87^\circ$. (a) Encontre a estimativa de Aristarco para $d_S/d_L$. (b) Com base nos valores conhecidos hoje, $d_S/d_L \approx 389$, ache o valor real de $\theta$ e critique o método de Aristarco.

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

## Como rodar

```bash
python solucao.py
```
