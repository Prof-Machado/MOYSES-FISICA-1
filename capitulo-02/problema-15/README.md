# **PROBLEMA 2.15 · O VASO QUE CAI DO EDIFÍCIO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 2, Problema 15.

## Enunciado

Um vaso de plantas despenca do topo de um prédio, cruzando a altura do 3º andar — a 20 m do solo — meio segundo antes de se chocar contra o chão. (a) Que altura tem o edifício? (b) A que rapidez — convertida tanto em m/s quanto em km/h — ele se choca com a calçada?

## Solução

**Velocidade no 3º andar.** Nos últimos 20 m, em 0,5 s:

$$20 = v_1(0{,}5) + \tfrac12(9{,}8)(0{,}5)^2 \Rightarrow v_1 = \frac{20 - 1{,}225}{0{,}5} = 37{,}55\ \text{m/s}$$

**(a)** O vaso partiu do repouso; até ganhar $v_1$ caiu $v_1^2/2g$:

$$H = 20 + \frac{37{,}55^2}{2(9{,}8)} = 20 + 71{,}9 \approx 92\ \text{m}$$

**(b)** $$v = v_1 + g(0{,}5) = 42{,}4\ \text{m/s} = 153\ \text{km/h}$$

## Resultado

![Resultado](resultado.png)

```text
v no 3º andar = 37.55 m/s
(a) H = 91.9 m
(b) v = 42.4 m/s = 153 km/h
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
