# **PROBLEMA 11.5 · O ÁTOMO DE BOHR**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 11, Problema 5.

## Enunciado

No modelo atômico de Bohr para o hidrogênio, o elétron (carga $-e$, com $e=1{,}60\times10^{-19}$ C, e massa $m=9{,}11\times10^{-31}$ kg) orbita em círculos ao redor do próton (carga $+e$, massa $1840\,m$, tomado como um centro de força praticamente fixo), sob a única ação da atração coulombiana entre as cargas. O postulado de Bohr afirma que o momento angular orbital só assume os valores $l_n = n\hbar$, com $n=1,2,3,\ldots$ e $\hbar=1{,}05\times10^{-34}$ J·s. (a) Determine o raio $r_1$ da órbita correspondente a $n=1$ e escreva $r_n$ como função de $r_1$. (b) Obtenha, em elétron-volts, a energia $E_1$ dessa órbita fundamental e escreva $E_n$ como função de $E_1$. (c) Calcule a razão $v_1/c$ entre a velocidade do elétron em $n=1$ e a velocidade da luz.

## Solução

Com $k = 1/4\pi\varepsilon_0 = 8{,}99\times10^{9}$ N·m²/C²:

$$\frac{mv^2}{r} = \frac{ke^2}{r^2},\qquad mvr = n\hbar$$

**(a)** $$r_n = \frac{n^2\hbar^2}{mke^2} = n^2r_1,\qquad r_1 = 0{,}53\times10^{-10}\ \text{m}$$

**(b)** $E = -\dfrac{ke^2}{2r}$ (Problema 10.3):

$$E_n = -\frac{mk^2e^4}{2n^2\hbar^2} = \frac{E_1}{n^2},\qquad E_1 = -13{,}7\ \text{eV} \approx -13{,}6\ \text{eV}$$

**(c)** $$\frac{v_1}{c} = \frac{ke^2}{\hbar c} = 7{,}3\times10^{-3} \approx \frac{1}{137}$$

## Resultado

![Resultado](resultado.png)

```text
r1 = 5.258e-11 m; E1 = -13.68 eV; v1/c = 7.306e-03 = 1/137
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
