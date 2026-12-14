# **PROBLEMA 11.9 · ESPALHAMENTO DE RUTHERFORD**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 11, Problema 9. Enunciado em paráfrase fiel.

## Enunciado

O espalhamento Rutherford é a deflexão de uma partícula (massa $m$, carga $Ze$) por outra (massa $M \gg m$, carga $Z'e$), tratada como centro de forças fixo, sob a força coulombiana. Para $Z$ e $Z'$ de mesmo sinal e a partícula lançada de muito longe com velocidade $v_0$ e parâmetro de choque $b$, a órbita é uma hipérbole. (a) Escreva o potencial efetivo $V_{ef}(r)$ em função de $b$ e $v_0$. (b) Calcule a distância $r_0$ de máxima aproximação em função de $b$ e $v_0$.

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

## Como rodar

```bash
python solucao.py
```
