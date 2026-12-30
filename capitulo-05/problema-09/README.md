# **PROBLEMA 5.9 · MÁQUINA DE ATWOOD**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 5, Problema 9.

## Enunciado

Numa máquina de Atwood (polia e corda de massa desprezível), duas massas $M$ e $m$ pendem presas pelas extremidades da mesma corda. Demonstre que a aceleração $a$ comum aos dois blocos e a tensão $T$ da corda valem $a = \left(\dfrac{M-m}{M+m}\right)g$ e $T = \dfrac{2mM}{M+m}\,g$.

## Solução

Corda inextensível: $M$ desce com aceleração $a$ e $m$ sobe com $a$. Polia e corda ideais: mesma $T$ nos dois lados.

$$M:\ Mg - T = Ma \qquad m:\ T - mg = ma$$

Somando: $(M-m)g = (M+m)a \Rightarrow a = \dfrac{M-m}{M+m}\,g$

Substituindo: $T = m(g + a) = mg\,\dfrac{2M}{M+m} = \dfrac{2mM}{M+m}\,g\ \ \blacksquare$

## Resultado

![Resultado](resultado.png)

```text
a = 1.960, T = 23.520; conferência: Mg - T = 5.880 = Ma = 5.880
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
