# **PROBLEMA 2.10 · O TREM ENTRE DUAS ESTAÇÕES**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 2, Problema 10.

## Enunciado

Um trem pode acelerar no máximo com módulo $a$ e frear no máximo com módulo $f$, e deve ir de uma estação a outra separadas por uma distância $d$. Duas estratégias de condução são possíveis: (a) ele pisa fundo no acelerador só até um certo ponto da viagem, e a partir dali passa a usar toda a força de frenagem disponível, parando certinho na estação seguinte; (b) acelera apenas até alcançar uma velocidade de cruzeiro, mantém-se nessa velocidade por um trecho, e só então começa a desacelerar. Usando diagramas de velocidade em função do tempo, mostre que a estratégia (a) sempre leva menos tempo, e encontre essa duração mínima como função dos parâmetros $a$, $f$ e $d$.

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

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
