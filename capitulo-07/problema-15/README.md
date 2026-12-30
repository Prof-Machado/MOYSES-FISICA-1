# **PROBLEMA 7.15 · O VAGÃO NO PLANO INCLINADO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 7, Problema 15.

## Enunciado

Um vagão de massa $m_1=4$ t repousa sobre um plano inclinado de $45^\circ$ e está conectado, por um sistema de cabo e polias, a uma massa suspensa $m_2=500$ kg. O cabo, preso a um suporte fixo no alto do plano, desce paralelo a ele, passa por uma polia móvel acoplada ao vagão, sobe até uma polia fixa no topo e desce verticalmente até a massa $m_2$. O cabo é inextensível e as massas de cabo e polias são desprezíveis. O coeficiente de atrito cinético entre o vagão e o plano vale $0{,}5$, e o sistema parte do repouso. Determine: (a) a relação entre os deslocamentos $s_1,s_2$ e entre as velocidades $v_1,v_2$ do vagão e da massa suspensa; (b) a distância percorrida pelo vagão ao longo do plano no instante em que sua velocidade atinge $4{,}5$ km/h, usando conservação de energia.

## Solução

**(a)** A polia móvel está no vagão: quando ele desce $s_1$ pelo plano, os dois trechos do cabo entre o suporte e o topo crescem $s_1$ cada um, e $m_2$ sobe $s_2 = 2s_1$. Logo $v_2 = 2v_1$.

O vagão desce: o peso ao longo do plano, $m_1g\sin45^\circ = 27{,}7$ kN, vence $2m_2g = 9{,}8$ kN mais o atrito máximo $\mu_cm_1g\cos45^\circ = 13{,}9$ kN.

**(b)** Trabalho do atrito = variação da energia mecânica:

$$m_1gs_1\sin45^\circ - \mu_cm_1gs_1\cos45^\circ - m_2g(2s_1) = \tfrac12m_1v_1^2 + \tfrac12m_2(2v_1)^2$$

Com $v_1 = 1{,}25$ m/s: $\ 4059\,s_1 = 3125 + 1562{,}5 \Rightarrow s_1 = 1{,}15$ m.

## Resultado

![Resultado](resultado.png)

```text
força líquida por metro = 4059.3 N; energia cinética = 4687.5 J; s1 = 1.155 m
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
