# **PROBLEMA 3.16 · O CANHÃO E A MONTANHA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 3, Problema 16.

## Enunciado

Um canhão lança um projétil por cima de uma montanha de altura $h$, de modo que ele passe quase tangenciando o cume $C$ no ponto mais alto da trajetória. A distância horizontal entre o canhão e o cume é $R$. Atrás da montanha há uma depressão de profundidade $d$ (Fig. 3.36). Determine a distância horizontal entre o ponto de lançamento $O$ e o ponto $P$ onde o projétil atinge o solo, em função de $R$, $d$ e $h$.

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

## Como rodar

```bash
python solucao.py
```
