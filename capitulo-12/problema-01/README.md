# **PROBLEMA 12.1 · TEOREMA DOS EIXOS PERPENDICULARES**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 12, Problema 1. Enunciado em paráfrase fiel.

## Enunciado

Demonstre o teorema dos eixos perpendiculares: o momento de inércia de uma placa plana delgada, de forma arbitrária, em relação a um eixo $Oz$ perpendicular ao seu plano (com $O$ no plano da placa) é a soma dos momentos de inércia em relação aos eixos $Ox$ e $Oy$, que formam com $Oz$ um sistema ortogonal.

## Solução

Na placa todos os pontos têm $z = 0$. A distância de um elemento $dm$ a cada eixo é:

$$Oz:\ \sqrt{x^2 + y^2},\qquad Ox:\ \lvert y\rvert,\qquad Oy:\ \lvert x\rvert$$

$$I_z = \int(x^2 + y^2)\,dm = \int y^2\,dm + \int x^2\,dm = I_x + I_y$$

## Resultado

![Resultado](resultado.png)

```text
placa irregular: Ix = 0.18685, Iy = 0.35189, Ix + Iy = 0.53874, Iz = 0.53874
```

## Como rodar

```bash
python solucao.py
```
