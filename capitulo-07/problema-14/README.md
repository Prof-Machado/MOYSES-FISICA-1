# **PROBLEMA 7.14 · TRABALHOS VIRTUAIS**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 7, Problema 14.

## Enunciado

Dois sistemas mecânicos em equilíbrio estático são descritos a seguir; para cada um, deduza a condição de equilíbrio avaliando como a energia se comportaria sob uma perturbação infinitesimal compatível com os vínculos (o método do trabalho virtual). (a) Uma alavanca ideal sustenta massas $m_1$ e $m_2$, presas a distâncias $l_1$ e $l_2$ do ponto de apoio, respectivamente. (b) Duas faces de um plano inclinado duplo, com inclinações $\theta_1$ e $\theta_2$, sustentam massas $m_1$ e $m_2$ conectadas por um fio inextensível que passa por uma polia comum, situada no vértice superior.

## Solução

**(a) Alavanca.** Giro virtual $\delta\varphi$: $m_1$ sobe $l_1\delta\varphi$ e $m_2$ desce $l_2\delta\varphi$.

$$\delta W = -m_1g\,l_1\delta\varphi + m_2g\,l_2\delta\varphi = 0 \Rightarrow m_1l_1 = m_2l_2$$

**(b) Plano duplo.** Fio inextensível: $m_2$ desce $\delta s$ ao longo do seu plano e $m_1$ sobe $\delta s$ ao longo do seu.

$$\delta W = m_2g\,\delta s\sin\theta_2 - m_1g\,\delta s\sin\theta_1 = 0 \Rightarrow m_1\sin\theta_1 = m_2\sin\theta_2$$

## Resultado

![Resultado](resultado.png)

```text
(a) m2 = 2.0000000000000004: dW = 0.00e+00
(b) m2 = 1.7321: dW = 0.00e+00
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
