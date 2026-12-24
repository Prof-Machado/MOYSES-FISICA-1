# **PROBLEMA 6.11 · O POÇO DE POTENCIAL**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 6, Problema 11.

## Enunciado

Uma partícula de massa $m$ move-se em uma dimensão com a energia potencial $U(x)$ da figura: no "poço" entre $x_1$ e $x_2$ (largura $l$) o potencial é constante e igual a $V_0$; nas bordas ele sobe abruptamente até $V_1$ (idealização de um potencial que varia rapidamente). A partícula está dentro do poço com energia $E$, com $V_0 < E < V_1$. Mostre que o movimento será periódico e calcule o período.

## Solução

Dentro do poço $U = V_0$ é constante: não há força, e a partícula anda com velocidade constante

$$v = \sqrt{\frac{2(E - V_0)}{m}}$$

Nas bordas $U$ sobe até $V_1 > E$: a partícula não passa (pontos de retorno) e volta com a mesma rapidez. O movimento é um vaivém que se repete: **periódico**. Ida e volta:

$$\tau = \frac{2l}{v} = l\sqrt{\frac{2m}{E - V_0}}$$

> **Resposta do livro:** No livro a resposta aparece como $T = 2l/\sqrt{2m(E-V_0)}$, que não tem dimensão de tempo; a forma correta é $2l\big/\sqrt{2(E-V_0)/m}$, igual à desta solução.

## Resultado

![Resultado](resultado.png)

```text
exemplo: v = 2.000, 2l/v = 2.0000, l*sqrt(2m/(E-V0)) = 2.0000
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```
