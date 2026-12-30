# **PROBLEMA 11.9 · ESPALHAMENTO DE RUTHERFORD**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 11, Problema 9.

## Enunciado

O espalhamento de Rutherford descreve o desvio que uma carga pontual (massa $m$, carga $Ze$) sofre ao se aproximar de uma segunda carga (massa $M$, carga $Z'e$) sob a ação exclusiva da interação coulombiana, considerando-se $M\gg m$ para que essa segunda partícula atue como centro de forças praticamente imóvel. Quando $Z$ e $Z'$ têm o mesmo sinal e a partícula incidente parte de uma distância muito grande, com rapidez $v_0$ e parâmetro de impacto $b$, sua trajetória descreve uma hipérbole. (a) Em função dos parâmetros $b$ e $v_0$ que caracterizam a trajetória, obtenha a expressão do potencial efetivo $V_{ef}(r)$ para esse sistema. (b) Determine, também como função de $b$ e $v_0$, qual é o valor $r_0$ que separa as duas partículas no instante de maior proximidade entre elas.

## Solução

Com $\kappa = ZZ'e^2/4\pi\varepsilon_0$ (no sistema gaussiano, $\kappa = ZZ'e^2$): $U = \kappa/r$, e $l = mv_0b$.

**(a)** $$V_{ef}(r) = \frac{\kappa}{r} + \frac{mv_0^2b^2}{2r^2}$$

**(b)** Na máxima aproximação $v_r = 0$: $\ \tfrac{1}{2}mv_0^2 = V_{ef}(r_0)$, ou $\ \tfrac{1}{2}mv_0^2r_0^2 - \kappa r_0 - \tfrac{1}{2}mv_0^2b^2 = 0$:

$$r_0 = \frac{\kappa}{mv_0^2}\left\{1 + \left[1 + \left(\frac{mv_0^2b}{\kappa}\right)^2\right]^{1/2}\right\}$$

Para $b = 0$ (choque frontal), $r_0 = 2\kappa/mv_0^2$.

## Resultado

![Resultado](resultado.png)

```text
b = 2.01: r0 = 3.2421; V_ef(r0) = 0.5000 = mv0²/2 = 0.5
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
