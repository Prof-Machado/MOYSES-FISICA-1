# **PROBLEMA 7.15 · O VAGÃO NO PLANO INCLINADO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 7, Problema 15.

## Enunciado

Um vagão de massa $m_1 = 4$ t está num plano inclinado de 45°, ligado a uma massa suspensa $m_2 = 500$ kg pelo sistema de cabo e polias da figura: o cabo, preso a um suporte no alto, desce paralelo ao plano, passa por uma polia presa ao vagão, sobe até uma polia fixa no topo e desce até $m_2$. O cabo é inextensível e as massas do cabo e das polias são desprezíveis. O coeficiente de atrito cinético entre o vagão e o plano é 0,5 e o sistema é solto do repouso. (a) Determine as relações entre os deslocamentos $s_1$ e $s_2$ e as velocidades $v_1$ e $v_2$ de $m_1$ e $m_2$. (b) Usando a conservação da energia, calcule a distância percorrida pelo vagão ao longo do plano quando sua velocidade atingir 4,5 km/h.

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

## Como rodar

```bash
python solucao.py
```
