# **PROBLEMA 10.6 · A MASSA DA GALÁXIA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 10, Problema 6.

## Enunciado

Supondo que a atração da galáxia (massa $M_g$, raio $R_g$) aja como se toda a massa estivesse no centro, e comparando a órbita circular de uma estrela na beirada da galáxia, de velocidade $v_g$, com a da Terra em torno do Sol (raio $R$, velocidade $v$), mostre que $M_g/M_s = (R_gv_g^2)/(Rv^2)$. O Sistema Solar gira em torno do centro galáctico a cerca de 200 km/s, a uma distância de cerca de $(3/5)R_g$. (a) Estime $v_g$ usando o resultado (b) do Problema 3. (b) Estime $M_g/M_s$, sabendo que $R_g \sim 5\times10^{4}$ anos-luz.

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

## Como rodar

```bash
python solucao.py
```
