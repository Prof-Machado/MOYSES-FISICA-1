# **PROBLEMA 2.17 · GRÁFICO V × T DA FIG. 2.19**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 2, Problema 17.

## Enunciado

A Fig. 2.19 do livro dá a velocidade de uma partícula que parte da origem e se move ao longo de $Ox$. Lido na figura: $v$ cresce linearmente de 0 a 12 m/s entre 0 e 8 s; cai linearmente de 12 m/s a −12 m/s entre 8 s e 12 s; e fica em −12 m/s de 12 s a 16 s. (a) Trace os gráficos de $a(t)$ e $x(t)$ para $0 \le t \le 16$ s. (b) Quantos metros a partícula terá percorrido ao todo (para a frente e para trás) ao fim de 12 s? (c) Qual é o valor de $x$ nesse instante?

## Solução

**(a)** Aceleração por trechos: $+1{,}5\ \text{m/s}^2$ (0–8 s), $-6\ \text{m/s}^2$ (8–12 s), $0$ (12–16 s). $x(t)$ é a área acumulada sob $v(t)$: sobe até $t = 10$ s (onde $v = 0$), depois volta (gráfico).

**(b)** Ida (0–10 s, triângulo de base 10 e altura 12) e volta (10–12 s, base 2 e altura 12):

$$s = \tfrac12(10)(12) + \tfrac12(2)(12) = 60 + 12 = 72\ \text{m}$$

**(c)** $$x(12) = 60 - 12 = 48\ \text{m}$$

## Resultado

![Resultado](resultado.png)

```text
(b) percorrido até 12 s = 72.0 m
(c) x(12) = 48.0 m
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```
