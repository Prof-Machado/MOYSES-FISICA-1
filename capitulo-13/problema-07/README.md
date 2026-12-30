# **PROBLEMA 13.7 · A SUPERFÍCIE DA ÁGUA NO BALDE GIRANTE**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 13, Problema 7.

## Enunciado

Um balde cilíndrico contendo água é posto a girar com velocidade angular constante $\omega$ em relação a um eixo vertical fixo. Depois que o regime permanente se estabelece — isto é, quando toda a massa líquida passa a acompanhar a rotação do recipiente sem deslizamento relativo —, mostre que a forma adquirida pela superfície livre é um paraboloide de revolução. Para isso, lembre que um líquido em repouso relativo não resiste a tensões tangenciais, de modo que, no referencial não inercial solidário ao balde, a resultante das forças sobre cada ponto da superfície deve ser perpendicular a ela. Escreva a equação dessa superfície tomando a origem no ponto onde ela intercepta o eixo $Oz$.

## Solução

No referencial do balde, um elemento de água à distância $\rho$ do eixo sente $-mg\,\hat z$ e a força centrífuga $m\omega^2\rho\,\hat\rho$. A superfície $z(\rho)$ é perpendicular à resultante:

$$\frac{dz}{d\rho} = \frac{\omega^2\rho}{g} \Rightarrow z = \frac{\omega^2\rho^2}{2g}$$

Girada em torno de $Oz$, essa parábola gera um paraboloide de revolução.

## Resultado

![Resultado](resultado.png)

```text
omega = 8.0 rad/s: desnível borda-centro = 7.35 cm
```

## Dossiê completo (LaTeX)

[SOLUÇÃO/solucao.pdf](SOLUÇÃO/solucao.pdf) · [SOLUÇÃO/solucao.tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
