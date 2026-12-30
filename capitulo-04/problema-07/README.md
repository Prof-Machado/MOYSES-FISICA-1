# **PROBLEMA 4.7 · O SALTO DA PULGA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 4, Problema 7.

## Enunciado

Uma pulga de 2 mg consegue saltar verticalmente, atingindo 50 cm de altura. Durante o breve intervalo em que as patas se esticam para gerar o impulso do salto, seu corpo sobe 1 mm antes que elas deixem o solo. Obtenha, em kgf, a força média que a pulga exerceu sobre o chão nesse salto, e confronte esse valor com o peso do inseto.

## Solução

Velocidade de decolagem para subir $H = 0{,}50$ m: $v^2 = 2gH$.

Aceleração média no impulso de $s = 1$ mm:

$$a = \frac{v^2}{2s} = g\,\frac{H}{s} = 500\,g$$

No impulso atuam a força do solo $N$ (para cima) e o peso:

$$N - mg = ma \Rightarrow N = m(g + 500g) = 501\,mg$$

$$N = 501\times2\times10^{-6}\ \text{kgf} \approx 1{,}0\times10^{-3}\ \text{kgf}$$

Pela 3ª lei, a pulga empurra o solo com essa força: ≈ **500 vezes o seu peso**.

## Resultado

![Resultado](resultado.png)

```text
N = 501 mg = 1.00e-03 kgf
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
