# **PROBLEMA 9.15 · A DESCOBERTA DO NÊUTRON**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 9, Problema 15.

## Enunciado

James Chadwick identificou o nêutron em 1932 a partir do seguinte fato experimental: bombardeando berílio com partículas alfa, surgiam partículas sem carga cuja massa e velocidade eram incógnitas. Ao colidirem elasticamente com prótons parados, essas partículas faziam os prótons recuarem com velocidade de até $3{,}3\times10^{7}$ m/s; já ao colidirem com núcleos de nitrogênio (cuja massa é cerca de 14 vezes a do próton), o recuo máximo observado era de $4{,}7\times10^{6}$ m/s, com margem de ±10%. Com base nesses dois valores, determine: (a) a razão entre a massa dessa partícula neutra e a massa do próton; (b) a rapidez dessas partículas desconhecidas.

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

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
