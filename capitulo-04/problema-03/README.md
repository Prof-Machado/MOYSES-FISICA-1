# **PROBLEMA 4.3 · CORDAS E VIGA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 4, Problema 3.

## Enunciado

No sistema da figura do livro, um bloco de 100 kg pende da corda vertical A, presa ao topo de uma viga C apoiada no chão a 45°; o topo da viga é preso ao chão pela corda B, que faz 30° com o chão (B fica do mesmo lado da viga, abaixo dela). Calcule as tensões nas cordas A e B e a compressão na viga C, desprezando as massas da viga e das cordas.

## Solução

**Corda A:** sustenta o bloco: $T_A = mg = 980$ N.

**Nó no topo da viga** (eixos $x$ para a direita, $y$ para cima): A puxa para baixo; B puxa para baixo e para a esquerda, a 30°; a viga comprimida empurra para cima e para a direita, a 45°.

$$x:\ -T_B\cos30^\circ + C\cos45^\circ = 0,\qquad y:\ -980 - T_B\sin30^\circ + C\sin45^\circ = 0$$

Como $\sin45^\circ = \cos45^\circ$, da 1ª: $C\sin45^\circ = T_B\cos30^\circ$. Na 2ª:

$$T_B(\cos30^\circ - \sin30^\circ) = 980 \Rightarrow T_B = \frac{980}{0{,}366} = 2{,}68\times10^{3}\ \text{N}$$

$$C = T_B\,\frac{\cos30^\circ}{\cos45^\circ} = 3{,}28\times10^{3}\ \text{N}$$

## Resultado

![Resultado](resultado.png)

```text
T_A = 980 N, T_B = 2677 N, C = 3279 N; soma das forças no nó = [0. 0.]
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```
