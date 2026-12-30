# **PROBLEMA 2.6 · ACELERAÇÃO CRESCENTE A = BT**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 2, Problema 6.

## Enunciado

Partindo do repouso na origem, uma partícula percorre uma trajetória retilínea durante 10 s, submetida a uma aceleração que cresce linearmente conforme $a = bt$, sendo $b = 0{,}5\ \text{m/s}^3$. Esboce, em função do tempo, os gráficos da velocidade $v$ e da posição $x$, e determine a forma analítica de $v(t)$.

## Solução

Integrando com $v(0)=0$ e $x(0)=0$:

$$v(t) = \int_0^t b\,t'\,dt' = \frac{b}{2}t^2 = 0{,}25\,t^2\ \ (\text{m/s}),\qquad
x(t) = \int_0^t \frac{b}{2}t'^2\,dt' = \frac{b}{6}t^3$$

Em $t = 10$ s: $v = 25$ m/s e $x = 83{,}3$ m.

## Resultado

![Resultado](resultado.png)

```text
v(t) = (b/2) t² = 0,25 t²
v(10) = 25 m/s, x(10) = 83.3 m
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
