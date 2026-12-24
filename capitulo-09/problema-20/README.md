# **PROBLEMA 9.20 · O MODELO DE NEWTON PARA A RESISTÊNCIA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 9, Problema 20.

## Enunciado

Newton propôs o seguinte modelo para a resistência de um fluido: o fluido é formado por um grande número ($n$ por unidade de volume) de partículas em repouso, de massa $m$ muito pequena. Um corpo de massa $M \gg m$, com velocidade $\mathbf v$, vai colidindo com elas e transferindo-lhes momento. A força de resistência resultante é proporcional a $v^2$. Calcule essa força para uma placa de área $A$ que se desloca perpendicularmente ao seu plano, em função de $A$, $v$ e da densidade $\rho = nm$.

## Solução

Como $M \gg m$, cada partícula, num choque elástico com a placa, sai com velocidade $2v$: recebe momento $2mv$.

Por unidade de tempo a placa varre o volume $Av$ e atinge $nAv$ partículas:

$$F = nAv\cdot2mv = 2\rho v^2A$$

dirigida em sentido **oposto** a $\mathbf v$ (reação sobre a placa).

## Resultado

![Resultado](resultado.png)

```text
F = 120.00 N; 2 rho v² A = 120.00 N
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```
