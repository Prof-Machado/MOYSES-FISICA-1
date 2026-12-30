# **PROBLEMA 6.12 · CARRINHO FREADO NA AREIA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 6, Problema 12.

## Enunciado

Partindo do topo de uma montanha-russa situado a 5 m de altura, um carrinho desce sem sofrer resistência alguma até alcançar o pé do percurso, no ponto A. Dali em diante, ele atravessa um trecho arenoso, indicado por AB na figura, que o vai freando por atrito até imobilizá-lo completamente — processo que leva 1,25 s. A partir desses dados, obtenha o valor numérico que mede o atrito cinético entre a areia e o carrinho.

## Solução

Em A: $\ v_A = \sqrt{2gh} = \sqrt{2(9{,}8)(5)} = 9{,}90$ m/s.

Na areia, a desaceleração é $\mu_c g$ e o carrinho para em $t$:

$$\mu_c g\,t = v_A \Rightarrow \mu_c = \frac{\sqrt{2gh}}{g\,t} = \frac{9{,}90}{9{,}8\times1{,}25} = 0{,}81$$

## Resultado

![Resultado](resultado.png)

```text
vA = 9.899 m/s; mu = 0.808
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
