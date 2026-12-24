# **PROBLEMA 2.10 · O TREM ENTRE DUAS ESTAÇÕES**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 2, Problema 10.

## Enunciado

Um trem com aceleração máxima $a$ e desaceleração máxima $f$ (módulo da aceleração de freada) tem de percorrer uma distância $d$ entre duas estações. O maquinista pode (a) acelerar ao máximo até certo ponto e então frear ao máximo até chegar; ou (b) acelerar até certa velocidade, mantê-la constante durante algum tempo e depois frear até a chegada. Mostre que a opção (a) minimiza o tempo de percurso (sugestão: use gráficos $v \times t$) e calcule o tempo mínimo em função de $a$, $f$ e $d$.

## Solução

**Gráfico $v\times t$.** A distância $d$ é a área sob a curva. As rampas têm inclinações fixas $a$ e $-f$. Na opção (a) a curva é um triângulo; na opção (b), um trapézio com a mesma área. O trapézio tem altura menor e, para ter a mesma área, precisa de uma base maior: o tempo é maior. Logo (a) é a mais rápida (gráfico).

**Tempo mínimo (triângulo).** Com pico $V$: $t_1 = V/a$, $t_2 = V/f$ e

$$d = \frac{V\,(t_1+t_2)}{2} = \frac{V^2}{2}\left(\frac1a+\frac1f\right) \Rightarrow V = \sqrt{\frac{2d\,a f}{a+f}}$$

$$t_{min} = V\left(\frac1a+\frac1f\right) = \sqrt{\frac{2d\,(a+f)}{a\,f}}$$

## Resultado

![Resultado](resultado.png)

```text
exemplo a=1.0, f=2.0, d=1000.0: t_min = 54.8 s = sqrt(2d(a+f)/(af)) = 54.8 s
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```
