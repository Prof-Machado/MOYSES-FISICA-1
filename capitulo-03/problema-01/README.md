# **PROBLEMA 3.1 · O CAÇADOR E O MACACO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 3, Problema 1.

## Enunciado

No problema do caçador e do macaco (Seç. 3.1): o caçador mira diretamente o macaco, que se solta do galho no instante do disparo. Mostre analiticamente que a bala atinge o alvo e calcule em que instante isso ocorre, para uma distância horizontal $d$ entre eles, altura $h$ do galho e velocidade inicial $v_0$ da bala. Interprete o resultado.

## Solução

Mira no macaco: $\tan\theta = h/d$, $\cos\theta = d/\sqrt{d^2+h^2}$.

**Bala:** $x = v_0\cos\theta\,t$, $\;y_b = v_0\sin\theta\,t - \tfrac12 g t^2$.

**Macaco:** $x = d$, $\;y_m = h - \tfrac12 g t^2$.

A bala chega a $x = d$ em
$$t^* = \frac{d}{v_0\cos\theta} = \frac{\sqrt{d^2+h^2}}{v_0}$$
e nesse instante
$$y_b = v_0\sin\theta\,t^* - \tfrac12 g t^{*2} = h - \tfrac12 g t^{*2} = y_m \ \ \blacksquare$$

**Interpretação:** sem gravidade a bala seguiria a reta da mira e o macaco ficaria parado. A gravidade faz os dois caírem a mesma altura $\tfrac12 g t^2$ no mesmo tempo, qualquer que seja $v_0$ (desde que $t^*$ seja menor que o tempo de queda do macaco até o chão).

## Resultado

![Resultado](resultado.png)

```text
v0 = 40: t* = 0.839 s, y_bala = y_macaco = 11.55 m
v0 = 30: t* = 1.118 s, y_bala = y_macaco = 8.88 m
v0 = 22: t* = 1.525 s, y_bala = y_macaco = 3.61 m
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```
