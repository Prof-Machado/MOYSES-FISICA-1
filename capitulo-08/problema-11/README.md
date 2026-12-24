# **PROBLEMA 8.11 · CM DA PLACA OABCD**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 8, Problema 11.

## Enunciado

(a) Ache as coordenadas do CM da placa homogênea OABCD da figura ($O = (0,0)$, $A = (1,0)$, $B = (1,1)$, $C = (\tfrac{1}{2},\tfrac{1}{2})$, $D = (0,1)$, em metros), dividindo-a em três triângulos iguais. (b) Mostre que se obtém o mesmo resultado calculando o CM do quadrado OABD e do triângulo BCD que dele foi removido, atribuindo massa negativa ao triângulo.

## Solução

**(a)** Triângulos $OAC$, $ABC$, $OCD$, cada um de área $\tfrac14$; o CM de cada um é a média dos vértices:

$$\left(\tfrac12,\tfrac16\right),\quad \left(\tfrac56,\tfrac12\right),\quad \left(\tfrac16,\tfrac12\right) \Rightarrow \mathbf R = \left(\tfrac12,\ \tfrac{7}{18}\right)$$

**(b)** Quadrado (área 1, CM $(\tfrac12,\tfrac12)$) menos triângulo $BCD$ (área $\tfrac14$, CM $(\tfrac12,\tfrac56)$):

$$\mathbf R = \frac{1\cdot(\tfrac12,\tfrac12) - \tfrac14(\tfrac12,\tfrac56)}{1 - \tfrac14} = \left(\tfrac12,\ \tfrac{7}{18}\right)$$

## Resultado

![Resultado](resultado.png)

```text
(a) [0.5    0.3889]; (b) [0.5    0.3889]; 7/18 = 0.3889
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```
