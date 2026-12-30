# **PROBLEMA 8.2 · O RECUO DO RIFLE**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 8, Problema 2.

## Enunciado

Apoiando contra o ombro um rifle de massa $M = 2$ kg, um atirador efetua um disparo: a bala, de massa $m = 15$ g, deixa a extremidade do cano com velocidade $v = 800$ m/s. Pede-se, nessas condições: (a) o módulo da velocidade com que a arma passa a recuar; (b) qual o impulso correspondente recebido pelo ombro do atirador; e (c), admitindo que esse recuo seja interrompido pelo ombro ao longo de um intervalo $\Delta t = 0{,}05$ s, qual a força média resultante, expressa tanto em newtons quanto em quilogramas-força.

## Solução

**(a)** Momento inicial nulo: $\ MV = mv$

$$V = \frac{0{,}015\times800}{2} = 6\ \text{m/s}$$

**(b)** O ombro leva a arma ao repouso: $\ I = MV = 12\ \text{N·s}$.

**(c)** $$\bar F = \frac{I}{\Delta t} = \frac{12}{0{,}05} = 240\ \text{N} \approx 24{,}5\ \text{kgf}$$

> **Resposta do livro:** (a) 2,4 m/s; (b) 12 N·s; (c) 240 N ≈ 24,5 kgf. O valor 2,4 m/s em (a) é incompatível com (b): com $I = 12$ N·s e $M = 2$ kg, $V = 6$ m/s.

## Resultado

![Resultado](resultado.png)

```text
(a) V = 6.00 m/s; (b) I = 12.0 N.s; (c) F = 240 N = 24.5 kgf
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
