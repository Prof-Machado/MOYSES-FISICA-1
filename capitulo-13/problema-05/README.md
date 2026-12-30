# **PROBLEMA 13.5 · O CAIXOTE NA CARROCERIA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 13, Problema 5.

## Enunciado

Pesando 200 kg, um caixote viaja sobre a carroceria de um caminhão que trafega a 90 km/h por uma via plana e reta. Ao notar um obstáculo adiante, o motorista aciona os freios e reduz a velocidade de modo uniforme, numa taxa de 2,5 m/s², até parar por completo. Só que o atrito entre o caixote e o piso da carroceria, cujo coeficiente vale 0,25, não é suficiente para acompanhar essa frenagem, de modo que a carga desliza para a frente. (a) Que velocidade ainda tem o caixote no momento em que o caminhão termina de parar? (b) Partindo de sua posição original na carroceria, a que distância o caixote finalmente se imobiliza?

## Solução

O atrito freia o caixote a $\mu g = 2{,}45$ m/s², menos que os 2,5 m/s² do caminhão: ele escorrega para a frente. Velocidade inicial: 25 m/s.

**(a)** O caminhão para em $t = 25/2{,}5 = 10$ s; nesse instante o caixote tem

$$v = 25 - 2{,}45\times10 = 0{,}5\ \text{m/s}$$

**(b)** O caixote para quando percorreu $\dfrac{25^2}{2\times2{,}45} = 127{,}55$ m; o caminhão percorreu $\dfrac{25^2}{2\times2{,}5} = 125$ m:

$$\Delta x = 2{,}55\ \text{m}$$

## Resultado

![Resultado](resultado.png)

```text
(a) v = 0.50 m/s; (b) Δx = 2.55 m
```

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```

## Dossiê completo (LaTeX)

[`SOLUÇÃO/solucao.pdf`](SOLUÇÃO/solucao.pdf) · [`SOLUÇÃO/solucao.tex`](SOLUÇÃO/solucao.tex)
