# **PROBLEMA 3.9 · SAQUE JORNADA NAS ESTRELAS**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 3, Problema 9.

## Enunciado

Um saque de voleibol, apelidado de "jornada nas estrelas", parte de um ponto a 14,5 m da rede. Durante o voo, a bola ganha 20 m de altura acima do nível de lançamento e depois retorna a essa mesma altura exatamente sobre o campo adversário, num local 1 m além da rede e deslocado 8 m à esquerda da posição inicial do saque. Determine: (a) o ângulo de lançamento; (b) a rapidez, convertida para km/h, com que a bola volta a passar pela altura de saída; (c) a duração total desse trecho da trajetória.

## Solução

**Alcance horizontal:** $15{,}5$ m para a frente e 8 m para o lado: $A = \sqrt{15{,}5^2 + 8^2} = 17{,}4$ m.

**Vertical:** subir 20 m: $v_{0y} = \sqrt{2g(20)} = 19{,}8$ m/s; tempo de voo $T = 2v_{0y}/g = 4{,}04$ s.

**Horizontal:** $v_{0h} = A/T = 4{,}32$ m/s.

**(a)** $\theta = \arctan(19{,}8/4{,}32) = 77{,}7^\circ$

**(b)** mesma altura → mesma velocidade: $v = \sqrt{19{,}8^2 + 4{,}32^2} = 20{,}3$ m/s $= 72{,}9$ km/h

**(c)** $T = 4{,}04$ s

## Resultado

![Resultado](resultado.png)

```text
alcance = 17.44 m, T = 4.04 s, vh = 4.32 m/s
(a) theta = 77.7 graus
(b) v = 20.3 m/s = 73.0 km/h
(c) T = 4.04 s
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
