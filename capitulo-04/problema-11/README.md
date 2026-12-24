# **PROBLEMA 4.11 · BLOCO PUXADO POR CORDA COM MASSA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 4, Problema 11.

## Enunciado

Um bloco de massa $M$ é puxado ao longo de uma superfície horizontal lisa por uma corda de massa $m$, sobre a qual se exerce uma força horizontal $\mathbf F$. Determine a aceleração $\mathbf a$ do bloco e da corda e a força $\mathbf T$ exercida pela corda sobre o bloco. Qual é o valor de $T$ se desprezarmos $m$ em confronto com $M$?

## Solução

**Bloco + corda** (só $F$ é externa na horizontal):

$$a = \frac{F}{M+m}$$

**Bloco sozinho** (só a corda o puxa):

$$T = Ma = \frac{M}{M+m}\,F$$

**Corda leve** ($m \ll M$): $T \to F$. A corda sem massa transmite a força inteira.

## Resultado

![Resultado](resultado.png)

```text
m = 1.0: a = 1.6667, T = 8.3333  (F = 10.0)
m = 0.1: a = 1.9608, T = 9.8039  (F = 10.0)
m = 0.001: a = 1.9996, T = 9.9980  (F = 10.0)
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```
