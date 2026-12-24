# **PROBLEMA 4.8 · O MARTELO E O PREGO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 4, Problema 8.

## Enunciado

Um martelo atinge um prego com velocidade $v$, fazendo-o penetrar uma profundidade $l$ numa prancha de madeira. Mostre que a razão entre a força média exercida sobre o prego e o peso do martelo é igual a $h/l$, onde $h$ é a altura de queda livre que daria ao martelo a velocidade $v$. Estime a ordem de grandeza dessa razão para valores típicos de $v$ e $l$.

## Solução

Queda livre equivalente: $v^2 = 2gh$. O martelo (massa $M$) para em $l$ com desaceleração média $a = v^2/2l$; a força média que ele faz sobre o prego é

$$\bar F = M\frac{v^2}{2l} = M\frac{2gh}{2l} = Mg\,\frac hl \ \Rightarrow\ \frac{\bar F}{Mg} = \frac hl\ \ \blacksquare$$

**Valores típicos:** $v \approx 5$ m/s ($h = v^2/2g \approx 1{,}3$ m) e $l \approx 1$ cm:

$$\frac{\bar F}{Mg} \approx \frac{1{,}3}{0{,}01} \sim 10^{2}$$

## Resultado

![Resultado](resultado.png)

```text
h = 1.28 m, razão = h/l = 128  ->  ordem 10^2
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```
