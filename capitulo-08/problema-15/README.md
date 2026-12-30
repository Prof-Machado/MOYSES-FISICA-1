# **PROBLEMA 8.15 · O EMPUXO DO AVIÃO A JATO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 8, Problema 15.

## Enunciado

Voando a $900$ km/h, um avião a jato tem seus motores admitindo, a cada segundo, um volume de $150$ m$^3$ de ar (densidade $1{,}3$ kg/m$^3$); depois de passar pela combustão, esse mesmo ar é lançado para trás a $600$ m/s em relação à aeronave. Com base nesses dados, obtenha: (a) o empuxo resultante sobre o avião, expresso em newtons e também em quilogramas-força; (b) a potência fornecida pelos jatos, em watts e em cavalos-vapor.

## Solução

Vazão de massa: $\ \dot m = 150\times1{,}3 = 195$ kg/s. No referencial do avião, o ar entra a $v = 250$ m/s e sai a $u = 600$ m/s:

**(a)** $$F = \dot m\,(u - v) = 195\times350 = 6{,}83\times10^{4}\ \text{N} = 6{,}96\times10^{3}\ \text{kgf}$$

**(b)** $$\mathcal P = Fv = 6{,}83\times10^{4}\times250 = 1{,}71\times10^{7}\ \text{W} \approx 2{,}29\times10^{4}\ \text{hp}$$

> **Resposta do livro:** (b) 1,71 × 10⁷ W = 2.290 hp; a conversão correta (1 hp = 746 W) dá cerca de 22 900 hp.

## Resultado

![Resultado](resultado.png)

```text
(a) F = 68250 N = 6964 kgf; (b) P = 1.706e+07 W = 22872 hp
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
