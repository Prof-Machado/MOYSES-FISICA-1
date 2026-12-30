# **PROBLEMA 6.4 · POLIA MÓVEL E POLIA FIXA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 6, Problema 4.

## Enunciado

Todas as polias e os fios do arranjo têm massa desprezível: um fio amarrado ao teto desce, contorna por baixo uma roldana móvel que carrega $m_1 = 1$ kg, volta a subir até uma roldana fixa presa ao teto e desce de novo, terminando em $m_2 = 2$ kg. Partindo do repouso, com as duas massas a distâncias $l_1$ e $l_2$ do teto, o conjunto é liberado. (a) Obtenha, pelo balanço de energia, com que rapidez cada massa se move no instante em que $m_2$ já tiver descido uma distância $x_2$. (b) A partir disso, determine as acelerações $a_1$ e $a_2$. (c) Confirme tudo isso aplicando diretamente as leis de Newton ao sistema.

## Solução

Vínculo do fio: quando $m_2$ desce $x_2$, a polia móvel (e $m_1$) sobe $x_2/2$; logo $v_1 = v_2/2$.

**(a)**
$$m_2gx_2 - m_1g\frac{x_2}{2} = \frac12m_2v_2^2 + \frac12m_1\frac{v_2^2}{4} \Rightarrow 1{,}5\,g\,x_2 = 1{,}125\,v_2^2$$

$$v_2 = \sqrt{\tfrac43\,g\,x_2} = 2\sqrt{gx_2/3}\ \ (\downarrow),\qquad v_1 = \sqrt{gx_2/3}\ \ (\uparrow)$$

**(b)** $v^2 = 2a\,\Delta$: $\ a_2 = \dfrac{v_2^2}{2x_2} = \dfrac23g = 6{,}53$ m/s² $(\downarrow)$, $\ a_1 = \dfrac{v_1^2}{x_2} = \dfrac13g = 3{,}27$ m/s² $(\uparrow)$.

**(c)** $m_2g - T = m_2a_2$, $\ 2T - m_1g = m_1a_1$, $\ a_1 = a_2/2$:
$$2(2g - 2a_2) - g = \frac{a_2}{2} \Rightarrow a_2 = \frac23g,\quad T = \frac23g = 6{,}53\ \text{N}\ ✓$$

## Resultado

![Resultado](resultado.png)

```text
Newton: a2 = 6.533 (2g/3 = 6.533), a1 = 3.267 (g/3), T = 6.533 N
energia, x2 = 1 m: v2 = 3.615 m/s, v1 = 1.807 m/s; v2²/(2 x2) = 6.533
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
