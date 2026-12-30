# **PROBLEMA 2.11 · MALABARISMO COM DUAS BOLAS**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 2, Problema 11.

## Enunciado

No treino de malabarismo com duas bolas, cada uma deve subir até no máximo 2 m de altura antes de ser relançada. Com que intervalo de tempo e com qual velocidade inicial as bolas precisam ser lançadas para cima?

## Solução

**Velocidade de lançamento** para subir $h = 2$ m:

$$v_0 = \sqrt{2gh} = \sqrt{2(9{,}8)(2)} = 6{,}26\ \text{m/s}$$

**Tempo de voo** de cada bola (subida + descida):

$$T = \frac{2v_0}{g} = \frac{2(6{,}26)}{9{,}8} = 1{,}28\ \text{s}$$

Com duas bolas sempre no ar, uma é lançada quando a outra está no topo, ou seja, a cada meio voo:

$$\Delta t = \frac{T}{2} = 0{,}64\ \text{s}$$

## Resultado

![Resultado](resultado.png)

```text
v0 = 6.26 m/s, voo = 1.28 s, intervalo = 0.64 s
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
