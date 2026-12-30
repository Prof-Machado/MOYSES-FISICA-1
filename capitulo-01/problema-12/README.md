# **PROBLEMA 1.12 · O PARSEC**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 1, Problema 12.

## Enunciado

Por definição, um parsec corresponde à distância na qual o raio médio da órbita terrestre (uma unidade astronômica) subtende um ângulo de paralaxe igual a um segundo de arco. Determine quantos metros e quantos anos-luz equivalem a essa distância.

## Solução

$$1'' = \frac{1}{3600}\cdot\frac{\pi}{180} = 4{,}848\times10^{-6}\ \text{rad}$$

Para ângulo pequeno, $\tan\theta \approx \theta$:

$$1\ \text{pc} = \frac{1\ \text{UA}}{\theta} = \frac{1{,}496\times10^{11}\ \text{m}}{4{,}848\times10^{-6}} = 3{,}086\times10^{16}\ \text{m}$$

Com $1\ \text{ano-luz} = c\times1\ \text{ano} = 3{,}00\times10^{8}\times3{,}156\times10^{7} = 9{,}46\times10^{15}$ m:

$$1\ \text{pc} = \frac{3{,}086\times10^{16}}{9{,}46\times10^{15}} = 3{,}26\ \text{anos-luz}$$

## Resultado

![Resultado](resultado.png)

```text
1 pc = 3.086e+16 m = 3.26 anos-luz
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
