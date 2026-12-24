# **PROBLEMA 5.15 · EQUILÍBRIO NO PLANO DE 45°**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 5, Problema 15.

## Enunciado

No sistema da figura, o bloco 1, de 10 kg, está num plano inclinado de 45°, com coeficiente de atrito estático 0,5; um fio paralelo ao plano passa por uma polia no topo e sustenta o bloco 2, pendurado. Entre que valores mínimo e máximo pode variar a massa $m$ do bloco 2 para que o sistema permaneça em equilíbrio?

## Solução

Componente do peso de 1 ao longo do plano: $Mg\sin45^\circ$; atrito máximo: $\mu Mg\cos45^\circ$.

**$m$ mínimo** (1 quase descendo, atrito para cima): $\ mg = Mg(\sin45^\circ - \mu\cos45^\circ)$
$$m_{min} = 10(0{,}707)(0{,}5) = 3{,}5\ \text{kg}$$

**$m$ máximo** (1 quase subindo, atrito para baixo): $\ mg = Mg(\sin45^\circ + \mu\cos45^\circ)$
$$m_{max} = 10(0{,}707)(1{,}5) = 10{,}6\ \text{kg}$$

## Resultado

![Resultado](resultado.png)

```text
m min = 3.54 kg, m max = 10.61 kg
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```
