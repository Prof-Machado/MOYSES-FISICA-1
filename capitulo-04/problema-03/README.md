# **PROBLEMA 4.3 · CORDAS E VIGA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 4, Problema 3.

## Enunciado

No sistema da figura, um corpo de 100 kg está suspenso por uma corda vertical A presa ao topo de uma viga C, que se apoia no chão formando 45° com ele; o mesmo topo da viga é fixado ao solo por uma segunda corda B, inclinada 30° em relação ao chão e situada do mesmo lado da viga, por baixo dela. Determine, sem considerar os pesos da viga nem das cordas, as trações em A e em B, bem como a força de compressão suportada pela viga C.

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

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
