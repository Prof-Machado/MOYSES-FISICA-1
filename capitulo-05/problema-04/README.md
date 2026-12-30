# **PROBLEMA 5.4 · BOLINHAS DE ISOPOR CARREGADAS**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 5, Problema 4.

## Enunciado

Duas esferinhas de isopor, com 0,5 g de massa cada, pendem de fios de 30 cm presos num ponto comum. Ao receberem a mesma carga elétrica, os fios se abrem até um ângulo de 60° entre eles. Determine essa carga.

## Solução

Cada fio faz 30° com a vertical; a distância entre as bolinhas é $r = 2(0{,}30)\sin30^\circ = 0{,}30$ m.

Equilíbrio de uma bolinha: $\ T\cos30^\circ = mg$, $\ T\sin30^\circ = F_e$, logo

$$F_e = mg\tan30^\circ = 5\times10^{-4}(9{,}8)(0{,}577) = 2{,}83\times10^{-3}\ \text{N}$$

$$\frac{kq^2}{r^2} = F_e \Rightarrow q = r\sqrt{\frac{F_e}{k}} = 0{,}30\sqrt{\frac{2{,}83\times10^{-3}}{8{,}99\times10^{9}}} = 1{,}7\times10^{-7}\ \text{C}$$

## Resultado

![Resultado](resultado.png)

```text
r = 0.30 m, F = 2.829e-03 N, q = 1.68e-07 C
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
