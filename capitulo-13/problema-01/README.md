# **PROBLEMA 13.1 · O CAÇADOR E O MACACO, VISTO PELO MACACO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 13, Problema 1.

## Enunciado

Retome o episódio envolvendo o caçador e o macaco, descrito no Capítulo 3, Problema 1, porém agora conduza a análise a partir do referencial do macaco, que cai livremente assim que ocorre o disparo. Já se sabe que, visto pelo caçador, o percurso da bala é uma parábola. A pergunta é: qual curva a bala percorre aos olhos do macaco? Que classificação cabe a esse movimento? E quanto tempo transcorre entre o disparo e o encontro da bala com o macaco?

## Solução

O macaco cai em queda livre a partir do instante do disparo: seu referencial tem aceleração $\mathbf g$. Nele a força de inércia $-m\mathbf g$ cancela o peso da bala, que fica livre de forças.

A bala parte do caçador, apontada para o macaco, com velocidade $\mathbf v_0$ (macaco e caçador começam em repouso relativo): **trajetória retilínea, movimento uniforme**, direto para o macaco.

$$t = \frac{l}{v_0}$$

com $l$ a distância inicial entre o cano e o macaco.

## Resultado

![Resultado](resultado.png)

```text
t = l/v0 = 0.750 s; distância final bala-macaco = 3.55e-15 m
```

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```

## Dossiê completo (LaTeX)

[`SOLUÇÃO/solucao.pdf`](SOLUÇÃO/solucao.pdf) · [`SOLUÇÃO/solucao.tex`](SOLUÇÃO/solucao.tex)
