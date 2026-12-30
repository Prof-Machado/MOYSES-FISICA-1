# **PROBLEMA 4.11 · BLOCO PUXADO POR CORDA COM MASSA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 4, Problema 11.

## Enunciado

Uma corda de massa $m$, sob a ação de uma força horizontal $\mathbf F$ aplicada numa de suas pontas, puxa um bloco de massa $M$ sobre uma superfície horizontal sem atrito. Obtenha a aceleração $\mathbf a$ comum ao bloco e à corda, assim como a força $\mathbf T$ com que a corda atua sobre o bloco. Para que valor tende $T$ quando a massa $m$ é desprezível diante de $M$?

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

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
