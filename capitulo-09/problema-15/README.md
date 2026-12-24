# **PROBLEMA 9.15 · A DESCOBERTA DO NÊUTRON**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 9, Problema 15.

## Enunciado

A descoberta do nêutron por Chadwick (1932) baseou-se nesta observação: o berílio bombardeado por partículas alfa produzia partículas neutras, de massa e velocidade desconhecidas. Em colisões elásticas com prótons, a velocidade máxima de recuo dos prótons era $3{,}3\times10^{7}$ m/s. Com núcleos de nitrogênio (massa ≈ 14 vezes a do próton), a velocidade máxima de recuo era $4{,}7\times10^{6}$ m/s ± 10%. O que se conclui sobre (a) a razão entre a massa das partículas neutras e a do próton; (b) a velocidade dessas partículas?

## Solução

O recuo máximo ocorre no choque frontal: $\ V_{alvo} = \dfrac{2m}{m + M}v$. Com $x = m/m_p$:

$$\frac{V_p}{V_N} = \frac{x + 14}{x + 1}$$

**(a)** $V_p/V_N = 7{,}0$ (entre 6,4 e 7,8 pelos ±10%):

$$x = \frac{14 - 7{,}0}{7{,}0 - 1} = 1{,}16\quad(\text{de } 0{,}91 \text{ a } 1{,}42) \Rightarrow x = 1{,}2 \pm 0{,}3$$

**(b)** $$v = V_p\,\frac{x + 1}{2x} = 3{,}1\times10^{7}\ \text{m/s}\quad(\text{de } 2{,}8 \text{ a } 3{,}5)$$

Partícula neutra de massa próxima à do próton: o **nêutron**.

## Resultado

![Resultado](resultado.png)

```text
−10%: V_N = 4.230e+06; Vp/VN = 7.801; m/mp = 0.911; v = 3.460e+07 m/s
central: V_N = 4.700e+06; Vp/VN = 7.021; m/mp = 1.159; v = 3.074e+07 m/s
+10%: V_N = 5.170e+06; Vp/VN = 6.383; m/mp = 1.415; v = 2.816e+07 m/s
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```
