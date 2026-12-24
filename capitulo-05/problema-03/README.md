# **PROBLEMA 5.3 · ÁTOMO DE HIDROGÊNIO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 5, Problema 3.

## Enunciado

No átomo de hidrogênio, a distância média entre o elétron e o próton é de aproximadamente 0,5 Å. Calcule a razão entre as atrações coulombiana e gravitacional das duas partículas no átomo. A que distância entre o elétron e o próton a atração coulombiana se tornaria igual à atração gravitacional existente entre eles no átomo? Compare com a distância Terra–Lua.

## Solução

As duas forças variam com $1/r^2$, então a razão não depende de $r$:

$$\frac{F_C}{F_G} = \frac{k e^2}{G m_e m_p} = \frac{8{,}99\times10^{9}\,(1{,}60\times10^{-19})^2}{6{,}67\times10^{-11}\,(9{,}11\times10^{-31})(1{,}67\times10^{-27})} = 2{,}3\times10^{39}$$

Para $F_C(r') = F_G(0{,}5\ \text{Å})$: $\ r' = r\sqrt{F_C/F_G} = 0{,}5\times10^{-10}\times4{,}8\times10^{19} = 2{,}4\times10^{9}$ m,

cerca de **6 vezes** a distância Terra–Lua ($3{,}84\times10^{8}$ m).

## Resultado

![Resultado](resultado.png)

```text
FC/FG = 2.268e+39; r' = 2.381e+09 m = 6.2 x Terra-Lua
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```
