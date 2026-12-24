# **PROBLEMA 7.8 · POTENCIAL NO SEMIESPAÇO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 7, Problema 8.

## Enunciado

Uma partícula está confinada ao semiespaço $z \ge 0$, sob a ação de forças conservativas de energia potencial $U(x, y, z) = F_0z + \tfrac12k(x^2 + y^2)$, com $F_0$ e $k$ positivos. (a) Calcule as componentes da força. (b) Que tipo de força atua ao longo do eixo $Oz$? (c) Que tipo de forças atuam no plano $xy$? (d) Qual é a forma das superfícies equipotenciais?

## Solução

**(a)** $\mathbf F = -\operatorname{grad}U$: $\quad F_x = -kx,\quad F_y = -ky,\quad F_z = -F_0$

**(b)** Ao longo de $Oz$: força **constante**, $-F_0\,\mathbf k$, como um peso uniforme.

**(c)** No plano $xy$: força **elástica** restauradora, $-k(x\,\mathbf i + y\,\mathbf j)$, central em relação ao eixo $Oz$ (oscilador harmônico bidimensional).

**(d)** $U = C$: $\ z = \dfrac{C}{F_0} - \dfrac{k}{2F_0}(x^2 + y^2)$, **paraboloides de revolução** em torno de $Oz$, com a concavidade para baixo.

## Resultado

![Resultado](resultado.png)

```text
-grad U = [-1.2  2.1 -2. ]; esperado [-1.2  2.1 -2. ]
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```
