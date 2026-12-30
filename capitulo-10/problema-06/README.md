# **PROBLEMA 10.6 · A MASSA DA GALÁXIA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 10, Problema 6.

## Enunciado

Admitindo que toda a massa da nossa galáxia, $M_g$, com raio $R_g$, se concentre no núcleo central, e tomando como referência o movimento de uma estrela na borda galáctica (velocidade $v_g$) frente ao deslocamento do nosso planeta ao redor do Sol (velocidade $v$, raio médio $R$, massa solar $M_s$), demonstre que $M_g/M_s = (R_gv_g^2)/(Rv^2)$. Considerando que o Sistema Solar se desloca a cerca de 200 km/s em torno do núcleo galáctico, numa distância de aproximadamente $(3/5)R_g$: (a) obtenha $v_g$ com base na resposta do item (b) do Problema 3; (b) determine a razão $M_g/M_s$, adotando para $R_g$ o valor de $5\times10^{4}$ anos-luz.

## Solução

Órbita circular: $GM = v^2r$. Para a estrela e para a Terra:

$$\frac{M_g}{M_s} = \frac{R_gv_g^2}{Rv^2}$$

**(a)** $v \propto r^{-1/2}$: $\ v_g = 200\sqrt{3/5} \approx 155$ km/s

**(b)** $R_g = 5\times10^{4}\times9{,}46\times10^{15} = 4{,}7\times10^{20}$ m, $R = 1{,}5\times10^{11}$ m, $v = 29{,}8$ km/s:

$$\frac{M_g}{M_s} = \frac{4{,}7\times10^{20}\times(155)^2}{1{,}5\times10^{11}\times(29{,}8)^2} \approx 9\times10^{10} \sim 10^{11}$$

## Resultado

![Resultado](resultado.png)

```text
(a) vg = 154.9 km/s; (b) Mg/Ms = 8.55e+10
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
