# **PROBLEMA 11.7 · ÓRBITAS PELO POTENCIAL EFETIVO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 11, Problema 7. Enunciado em paráfrase fiel.

## Enunciado

Usando o Problema 6 e a analogia com o movimento unidimensional num potencial (Seç. 6.5): (a) para a interação gravitacional do Probl. 6(c), calcule a distância $r_0$ do mínimo de $V_{ef}$ e a energia $E_0$ correspondente; mostre que $r_0$ é o raio da órbita circular de energia $E_0$. (b) Mostre que, para $0 > E > E_0$, $r$ oscila entre $r_p$ e $r_a$ (periélio e afélio da órbita elíptica de energia $E$); calcule o semieixo maior $a$ e mostre que $E$ só depende de $a$. (c) Calcule a velocidade numa órbita elíptica de semieixo $a$, à distância $r$ do centro. (d) Calcule a excentricidade $e$ em função de $a$, $E$ e $l$.

## Solução

**(a)** $\ \dfrac{dV_{ef}}{dr} = \dfrac{GMm}{r^2} - \dfrac{l^2}{mr^3} = 0$:

$$r_0 = \frac{l^2}{GMm^2},\qquad E_0 = V_{ef}(r_0) = -\frac{GMm}{2r_0}$$

Em $r_0$, $v_r = 0$ e $l = mr_0v$ dão $\dfrac{mv^2}{r_0} = \dfrac{GMm}{r_0^2}$: é a órbita circular.

**(b)** Pontos de retorno: $E = V_{ef}(r)$, ou $\ Er^2 + GMmr - \dfrac{l^2}{2m} = 0$. A soma das raízes é $r_p + r_a = -GMm/E = 2a$:

$$E = -\frac{GMm}{2a}$$

**(c)** $\ \tfrac{1}{2}mv^2 - \dfrac{GMm}{r} = -\dfrac{GMm}{2a} \Rightarrow v^2 = GM\left(\dfrac{2}{r} - \dfrac{1}{a}\right)$

**(d)** Produto das raízes: $r_pr_a = -\dfrac{l^2}{2mE}$. Com $r_{p,a} = a(1 \mp e)$, $r_pr_a = a^2(1 - e^2)$:

$$e = \sqrt{1 + \frac{l^2}{2ma^2E}}$$

## Resultado

![Resultado](resultado.png)

```text
r0 = 1, E0 = -0,5; E = -0.3: rp = 0.6126, ra = 2.7208, a = 1.6667 (-GMm/2E = 1.6667); e = 0.6325 = (ra-rp)/(ra+rp) = 0.6325
```

## Como rodar

```bash
python solucao.py
```
