# **PROBLEMA 6.3 · PARTÍCULA NO TRILHO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 6, Problema 3.

## Enunciado

Sobre um trilho retilíneo, uma partícula de 1 kg é lançada com rapidez inicial de 3 m/s, sofrendo a ação de uma força que depende da posição $x$ (medida a partir do ponto de partida) segundo $F(x) = -a - bx$, sendo $a = 4$ N e $b = 1$ N/m. (a) Localize os pontos do trilho em que a partícula fica momentaneamente parada. (b) Esboce como a rapidez varia entre esses pontos. (c) Classifique o tipo de força descrito por essa $F(x)$.

## Solução

Energia potencial com $U(0) = 0$: $\ U(x) = ax + \tfrac12bx^2 = 4x + \tfrac12x^2$. Energia total $E = \tfrac12(1)(3)^2 = 4{,}5$ J.

**(a)** $v = 0$ onde $U = E$: $\ \tfrac12x^2 + 4x - 4{,}5 = 0 \Rightarrow x^2 + 8x - 9 = 0 \Rightarrow x = 1$ m ou $x = -9$ m.

**(b)** $v(x) = \pm\sqrt{2(E - U)/m} = \pm\sqrt{9 - 8x - x^2}$ (gráfico): máxima, 5 m/s, em $x = -4$ m.

**(c)** $F = -b\,(x + 4)$: força **elástica** (lei de Hooke) com equilíbrio em $x = -4$ m; a partícula oscila entre $-9$ m e $1$ m.

## Resultado

![Resultado](resultado.png)

```text
raízes de x² + 8x - 9: [-9.  1.] ; v máx = 5.0 em x = -4.01
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
