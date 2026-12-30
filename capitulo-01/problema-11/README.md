# **PROBLEMA 1.11 · DIÂMETRO ANGULAR DO SOL**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 1, Problema 11.

## Enunciado

No instante do pôr do sol, o disco solar demora cerca de 2 minutos entre o primeiro contato com o horizonte e seu desaparecimento total. Com base nesse intervalo, calcule a abertura angular com que o Sol aparece no céu, visto da Terra, fornecendo o resultado em graus e também convertido para radianos.

## Solução

O céu gira 360° em 24 h (por simplicidade, Sol descendo perpendicular ao horizonte):

$$\omega = \frac{360^\circ}{24\times60\ \text{min}} = 0{,}25^\circ/\text{min}$$

Em 2 min o Sol percorre o próprio diâmetro:

$$\alpha = \omega\,\Delta t = 0{,}25\times2 = 0{,}5^\circ,\qquad
\alpha = 0{,}5\times\frac{\pi}{180} \approx 8{,}7\times10^{-3}\ \text{rad}$$

## Resultado

![Resultado](resultado.png)

```text
alfa = 0.50 graus = 8.73e-03 rad
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
