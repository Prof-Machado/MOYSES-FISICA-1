# **PROBLEMA 5.7 · BLOCO NA RAMPA COM ATRITO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 5, Problema 7.

## Enunciado

Com velocidade inicial de 5 m/s, um bloco sobe uma rampa inclinada a 45°; entre o bloco e a rampa há coeficiente de atrito cinético 0,3. Determine: (a) até onde, ao longo da rampa, o bloco consegue avançar; (b) quanto tempo dura essa subida; (c) quanto tempo o bloco gasta ao descer de volta; (d) com que rapidez ele retorna à base da rampa.

## Solução

**Subida** (atrito para baixo): $a_s = g(\sin45^\circ + \mu\cos45^\circ) = 9{,}01$ m/s²

(a) $d = v_0^2/2a_s = 1{,}39$ m $\qquad$ (b) $t_s = v_0/a_s = 0{,}56$ s

**Descida** (atrito para cima): $a_d = g(\sin45^\circ - \mu\cos45^\circ) = 4{,}85$ m/s² (como $\tan45^\circ > 0{,}3$, o bloco desce)

(c) $t_d = \sqrt{2d/a_d} = 0{,}76$ s $\qquad$ (d) $v = a_d t_d = 3{,}7$ m/s

## Resultado

![Resultado](resultado.png)

```text
a_sub = 9.009, a_desc = 4.851; d = 1.388 m, ts = 0.555 s, td = 0.756 s, v = 3.67 m/s
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
