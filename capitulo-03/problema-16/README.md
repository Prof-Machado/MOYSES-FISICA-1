# **PROBLEMA 3.16 · O CANHÃO E A MONTANHA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 3, Problema 16.

## Enunciado

Um projétil disparado por um canhão sobrevoa uma elevação de altura $h$, roçando de leve seu pico $C$ justamente no topo da sua trajetória parabólica, estando o canhão a uma distância horizontal $R$ desse pico. Do outro lado da elevação existe uma depressão com profundidade $d$ (ver Fig. 3.36). Expresse, em termos de $R$, $d$ e $h$, a distância horizontal entre o ponto de disparo $O$ e o ponto $P$ onde o projétil finalmente toca o solo.

## Solução

O topo da trajetória é $C$: altura $h$ a uma distância horizontal $R$.

Subida até o topo: $t_1 = \sqrt{2h/g}$, logo $v_x = R/t_1$.

Do topo ao ponto $P$ (queda de $h + d$, partindo de $v_y = 0$): $t_2 = \sqrt{2(h+d)/g}$.

$$OP = R + v_x t_2 = R + R\sqrt{\frac{h+d}{h}} = R\left(1 + \sqrt{1 + \frac dh}\right)$$

## Resultado

![Resultado](resultado.png)

```text
exemplo R=1000.0, h=400.0, d=100.0: simulação OP = 2118.03 m; fórmula = 2118.03 m
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
