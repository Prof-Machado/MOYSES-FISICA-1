# **PROBLEMA 4.12 · DISCO PUXADO POR UM PESO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 4, Problema 12.

## Enunciado

Em vez de aplicar a força $\mathbf F$ com esforço muscular (experiência da pág. 69), ela pode ser aplicada ao disco D, de massa $m$, pelo peso de uma massa $m'$ suspensa, ligada a D por um fio que passa por uma polia (massas do fio e da polia desprezíveis). (a) Calcule a aceleração $a$ do disco e mostre que, se $m'$ é desprezível em confronto com $m$, $a$ é diretamente proporcional a $m'$ e inversamente proporcional a $m$. (b) Calcule a tensão $T$ no fio (força aplicada a D) e mostre que, nas mesmas condições, ela se aproxima da força-peso de $m'$.

## Solução

Disco (mesa lisa): $T = ma$. Massa suspensa: $m'g - T = m'a$.

**(a)** Somando: $$a = \frac{m'}{m+m'}\,g \;\xrightarrow{\ m' \ll m\ }\; a \approx \frac{m'}{m}\,g$$
proporcional a $m'$ e inversamente proporcional a $m$.

**(b)** $$T = ma = \frac{m\,m'}{m+m'}\,g = \frac{m'g}{1 + m'/m} \;\xrightarrow{\ m' \ll m\ }\; T \approx m'g$$

## Resultado

![Resultado](resultado.png)

```text
m' = 0.5: a = 3.26667 (aprox 4.90000), T = 3.26667 (peso 4.90000)
m' = 0.05: a = 0.46667 (aprox 0.49000), T = 0.46667 (peso 0.49000)
m' = 0.005: a = 0.04876 (aprox 0.04900), T = 0.04876 (peso 0.04900)
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```
