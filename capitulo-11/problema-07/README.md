# **PROBLEMA 11.7 · ÓRBITAS PELO POTENCIAL EFETIVO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 11, Problema 7.

## Enunciado

Com base no potencial efetivo do problema anterior e explorando o paralelo com o movimento unidimensional sob um potencial (já discutido anteriormente no curso): (a) para a atração gravitacional entre duas massas tratada no item (c) do Problema 11.6, obtenha a distância $r_0$ onde $V_{ef}$ atinge seu mínimo e a energia $E_0$ associada a esse ponto; verifique que $r_0$ corresponde ao raio da órbita circular de energia $E_0$. (b) Mostre que, quando $0 > E > E_0$, o raio $r$ oscila entre dois valores extremos $r_p$ e $r_a$ — respectivamente o periélio e o afélio da trajetória elíptica correspondente; obtenha o semieixo maior $a$ dessa elipse e mostre que o valor de $E$ fica determinado unicamente por ele. (c) Determine a velocidade numa órbita elíptica de semieixo $a$, a uma distância $r$ do centro de força. (d) Obtenha a excentricidade $e$ em termos de $a$, $E$ e $l$.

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

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
