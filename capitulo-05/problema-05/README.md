# **PROBLEMA 5.5 · SUBIDA E DESCIDA COM RESISTÊNCIA DO AR**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 5, Problema 5.

## Enunciado

Considere que o ar resiste ao movimento com uma força proporcional à rapidez do corpo. Um pedregulho é lançado para cima a partir de certa altura: o tempo de subida até o ponto mais alto é maior, menor ou igual ao tempo que ele leva para descer de volta até essa altura? Justifique sua resposta.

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

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
