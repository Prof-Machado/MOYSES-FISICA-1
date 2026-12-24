# **PROBLEMA 3.9 · SAQUE JORNADA NAS ESTRELAS**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 3, Problema 9.

## Enunciado

Num jogo de vôlei, a 14,5 m da rede, é dado um saque "jornada nas estrelas". A bola sobe a 20 m acima da altura de lançamento e desce até essa mesma altura num ponto do campo adversário a 1 m da rede e 8 m à esquerda do ponto de lançamento. (a) Em que ângulo a bola foi lançada? (b) Com que velocidade (em km/h) volta a atingir a altura do lançamento? (c) Quanto tempo decorre nesse percurso?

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

## Como rodar

```bash
python solucao.py
```
