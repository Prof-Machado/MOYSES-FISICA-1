# **PROBLEMA 5.5 · SUBIDA E DESCIDA COM RESISTÊNCIA DO AR**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 5, Problema 5.

## Enunciado

Leve em conta a resistência do ar, supondo-a proporcional à magnitude da velocidade. Nessas condições, um pedregulho lançado verticalmente para cima, a partir de uma certa altura, demora mais, menos ou o mesmo tempo para subir até a altura máxima do que para voltar até a altura do lançamento? Explique.

## Solução

**Subida:** peso e resistência apontam para baixo; a desaceleração é **maior** que $g$.

**Descida:** a resistência aponta para cima; a aceleração é **menor** que $g$.

Compare a mesma altura na subida e na descida: a pedra perdeu energia com o atrito do ar, então passa por cada altura mais devagar ao descer do que ao subir. Com velocidades menores em todo o trajeto de mesma extensão, a descida leva mais tempo.

**A subida demora menos que a descida.** O gráfico mostra um exemplo numérico ($v_0 = 20$ m/s, $b/m = 0{,}5\ \text{s}^{-1}$).

## Resultado

![Resultado](resultado.png)

```text
subida 1.407 s, descida 1.835 s, altura máx 12.43 m
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```
