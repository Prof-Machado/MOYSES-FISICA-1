# **PROBLEMA 6.11 · O POÇO DE POTENCIAL**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 6, Problema 11.

## Enunciado

Considere uma partícula, de massa $m$, confinada a um movimento unidimensional descrito pela energia potencial $U(x)$ esquematizada na figura: entre as paredes em $x_1$ e $x_2$, separadas por uma largura $l$, $U$ permanece constante e igual a $V_0$, mas sobe de forma abrupta até $V_1$ assim que se atinge qualquer uma das bordas (essa subida brusca representa, de forma idealizada, um potencial que varia muito rapidamente numa região estreita). Supondo que a energia da partícula, $E$, satisfaça $V_0 < E < V_1$, enquanto ela está dentro desse poço, demonstre que o movimento resultante se repete em ciclos e determine a duração de cada ciclo.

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

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
