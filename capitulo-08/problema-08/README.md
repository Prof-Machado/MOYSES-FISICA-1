# **PROBLEMA 8.8 · O ROJÃO QUE EXPLODE**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 8, Problema 8.

## Enunciado

Um rojão lançado a 45° explode em dois fragmentos ao atingir sua altura máxima, de 25 m; os fragmentos saem horizontalmente. Um deles, de 100 g, cai no mesmo plano vertical da trajetória inicial, a 90 m do ponto de lançamento. O outro tem 50 g. (a) A que distância do ponto de lançamento cai o fragmento mais leve? (b) Que velocidades a explosão comunica aos dois fragmentos? (c) Qual é a energia mecânica liberada pela explosão?

## Solução

**Antes da explosão.** $H = \dfrac{v_0^2\sin^245°}{2g} = 25$ m $\Rightarrow v_0 = 31{,}3$ m/s, $v_x = 22{,}1$ m/s. Tempo de subida = tempo de queda $= \sqrt{2H/g} = 2{,}26$ s; a explosão ocorre em $x = 50$ m.

**Fragmento pesado:** anda 40 m em 2,26 s $\Rightarrow v_1 = 17{,}7$ m/s.

**(a)** Momento horizontal: $\ 0{,}15\times22{,}1 = 0{,}10\times17{,}7 + 0{,}05\,v_2 \Rightarrow v_2 = 31{,}0$ m/s

$$x_2 = 50 + 31{,}0\times2{,}26 = 120\ \text{m}$$

**(b)** Variações de velocidade: pesado $\ 17{,}7 - 22{,}1 = -4{,}43$ m/s; leve $\ 31{,}0 - 22{,}1 = +8{,}85$ m/s (horizontais).

**(c)** $$\Delta E = \tfrac{1}{2}(0{,}10)(4{,}43)^2 + \tfrac{1}{2}(0{,}05)(8{,}85)^2 = 2{,}94\ \text{J}$$

## Resultado

![Resultado](resultado.png)

```text
vx = 22.14; T = 2.259 s; v1 = 17.71; v2 = 30.99; (a) x2 = 120.0 m; (b) -4.43 e 8.85 m/s; (c) E = 2.940 J
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```
