# **PROBLEMA 4.12 · DISCO PUXADO POR UM PESO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 4, Problema 12.

## Enunciado

No lugar do esforço muscular usado na experiência da pág. 69 para gerar a força $\mathbf F$, é possível obter esse mesmo efeito sobre o disco D (massa $m$) por meio do peso de uma massa $m'$: um fio, cujo peso se despreza assim como o da polia por onde ele desliza, conecta D a essa massa suspensa. (a) Determine a aceleração $a$ do disco e verifique que ela varia diretamente com $m'$ e inversamente com $m$ quando $m'$ é muito menor que $m$. (b) Encontre a tensão $T$ no fio — a força de fato transmitida a D — e mostre que, nesse mesmo limite, ela tende ao peso de $m'$.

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

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
