# **PROBLEMA 4.8 · O MARTELO E O PREGO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 4, Problema 8.

## Enunciado

Um martelo, com velocidade $v$, atinge um prego e o faz avançar uma distância $l$ dentro de uma tábua de madeira. Demonstre que o quociente entre a força média aplicada ao prego e o peso do martelo vale $h/l$, sendo $h$ a altura de uma queda livre capaz de conferir ao martelo essa mesma velocidade $v$. Avalie, para valores usuais de $v$ e $l$, a ordem de grandeza desse quociente.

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

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
