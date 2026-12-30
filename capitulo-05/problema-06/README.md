# **PROBLEMA 5.6 · DUAS MOLAS E UM PESO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 5, Problema 6.

## Enunciado

Duas molas idênticas, sem massa e com 0,5 m de comprimento natural, prendem um ponto P a duas paredes afastadas por $d = 1$ m uma da outra; o sistema está em equilíbrio. Ao pendurar em P uma massa $m = 1$ kg, esse ponto desce $h = 15$ cm. Encontre a constante elástica $k$ das molas.

## Solução

Sem a massa, cada mola tem exatamente 0,5 m (relaxada). Com P 15 cm abaixo:

$$L = \sqrt{0{,}5^2 + 0{,}15^2} = 0{,}522\ \text{m},\qquad \Delta L = 0{,}022\ \text{m},\qquad \sin\alpha = 0{,}15/0{,}522 = 0{,}287$$

Equilíbrio vertical em P:

$$2k\,\Delta L\,\sin\alpha = mg \Rightarrow k = \frac{9{,}8}{2(0{,}0220)(0{,}287)} \approx 7{,}7\times10^{2}\ \text{N/m}$$

## Resultado

![Resultado](resultado.png)

```text
L = 0.5220 m, dL = 0.0220 m, sen = 0.2873, k = 775 N/m
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
