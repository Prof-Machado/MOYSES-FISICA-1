# **PROBLEMA 8.4 · A TROCA DA BOLA ENTRE PATINADORES**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 8, Problema 4.

## Enunciado

Uma patinadora e um patinador aproximam-se um do outro, deslizando sem atrito sobre o gelo, com velocidades de mesma magnitude, 0,5 m/s. Ela tem 50 kg, carrega uma bola de 1 kg e patina numa direção 10° a leste do norte. Ele tem 51 kg e vai 10° a oeste do norte. Antes de colidirem, ela lança a bola para ele, que a apanha; em consequência, passam a afastar-se um do outro. Ela se move agora a 0,51 m/s, numa direção 10° a oeste do norte. (a) Em que direção se move o patinador depois de apanhar a bola? (b) Com que velocidade? (c) Qual foi o momento transferido da patinadora para o patinador? (d) Com que velocidade e em que direção a bola foi lançada?

## Solução

Eixos: $x$ para leste, $y$ para norte; $s = \sin10°$, $c = \cos10°$.

| | antes | depois |
|---|---|---|
| ela (+ bola antes) | $51\times0{,}5\,(s,\ c) = (4{,}43;\ 25{,}11)$ | $50\times0{,}51\,(-s,\ c) = (-4{,}43;\ 25{,}11)$ |
| ele (+ bola depois) | $51\times0{,}5\,(-s,\ c) = (-4{,}43;\ 25{,}11)$ | $\mathbf p'$ |

Momento total $(0;\ 50{,}23)$ kg·m/s, conservado:

$$\mathbf p' = (4{,}43;\ 25{,}11)\ \text{kg·m/s}$$

**(a)** Direção **10° a leste do norte**. **(b)** $v' = \dfrac{25{,}5}{52} = 0{,}49$ m/s.

**(c)** $\Delta\mathbf p = \mathbf p' - (-4{,}43;\ 25{,}11) = (8{,}86;\ 0)$: **8,86 kg·m/s para leste**.

**(d)** Todo esse momento foi levado pela bola (1 kg) em relação ao solo: $\mathbf v_{bola} = (8{,}86;\ 0)$ m/s, **8,86 m/s de oeste para leste**.

## Resultado

![Resultado](resultado.png)

```text
(a) 10.0 graus a E do N; (b) v = 0.490 m/s; (c) dp = [8.86 0.  ]; (d) v_bola = [8.86 0.  ] m/s
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```
