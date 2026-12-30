# **PROBLEMA 8.8 · O ROJÃO QUE EXPLODE**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 8, Problema 8.

## Enunciado

No ponto mais alto de sua trajetória --- lançada a $45^\circ$ em relação à horizontal e atingindo $H = 25$ m de altura --- um rojão se parte em dois fragmentos, ambos passando a se mover horizontalmente. Um deles, com massa $m_1 = 100$ g, continua no mesmo plano vertical do lançamento e toca o solo $90$ m além do ponto de partida; o outro tem massa $m_2 = 50$ g. Pede-se: (a) em que ponto, medido a partir do lançamento, o fragmento menos massivo atinge o solo; (b) que velocidades a explosão imprime a cada um dos fragmentos; (c) qual foi a energia mecânica liberada no instante da explosão.

## Solução

**Antes da explosão.** $H = \dfrac{v_0^2\sin^245°}{2g} = 25$ m $\Rightarrow v_0 = 31{,}3$ m/s, $v_x = 22{,}1$ m/s. Tempo de subida = tempo de queda $= \sqrt{2H/g} = 2{,}26$ s; a explosão ocorre em $x = 50$ m.

**Fragmento pesado:** anda 40 m em 2,26 s $\Rightarrow v_1 = 17{,}7$ m/s.

**(a)** Momento horizontal: $\ 0{,}15\times22{,}1 = 0{,}10\times17{,}7 + 0{,}05\,v_2 \Rightarrow v_2 = 31{,}0$ m/s

$$x_2 = 50 + 31{,}0\times2{,}26 = 120\ \text{m}$$

**(b)** Variações de velocidade: pesado $\ 17{,}7 - 22{,}1 = -4{,}43$ m/s; leve $\ 31{,}0 - 22{,}1 = +8{,}85$ m/s (horizontais).

**(c)** $$\Delta E = \tfrac{1}{2}(0{,}10)(4{,}43)^2 + \tfrac{1}{2}(0{,}05)(8{,}85)^2 = 2{,}94\ \text{J}$$

## Resultado

![Resultado](resultado.png)

```text
vx = 22.14; T = 2.259 s; v1 = 17.71; v2 = 30.99; (a) x2 = 120.0 m; (b) -4.43 e 8.85 m/s; (c) E = 2.940 J
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
