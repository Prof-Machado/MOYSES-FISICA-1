# **PROBLEMA 9.20 · O MODELO DE NEWTON PARA A RESISTÊNCIA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 9, Problema 20.

## Enunciado

Para modelar a resistência que um fluido oferece ao deslocamento de um corpo em seu interior, Newton propôs o modelo a seguir: o fluido é formado por um grande número de partículas paradas, $n$ por unidade de volume, cada uma com massa $m$ muito pequena. Um corpo de massa $M$, bem maior que $m$, deslocando-se com velocidade $\mathbf v$, choca-se sucessivamente com essas partículas, cedendo-lhes momento. A força resultante dessa resistência cresce com o quadrado de $v$. Obtenha essa força no caso específico de uma placa de área $A$, deslocando-se na direção perpendicular ao seu próprio plano, escrevendo o resultado em termos de $A$ e $v$, e da densidade do fluido, $\rho = nm$.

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

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
