# **PROBLEMA 4.7 · O SALTO DA PULGA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 4, Problema 7.

## Enunciado

Uma pulga de 2 mg salta verticalmente até 50 cm de altura. No impulso (muito curto) em que estica as patas, ela se eleva 1 mm antes que as patas "decolem" do solo. Calcule a força média (em kgf) exercida pela pulga sobre o solo ao pular e compare-a com o peso dela.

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

## Como rodar

```bash
python solucao.py
```
