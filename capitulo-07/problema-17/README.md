# **PROBLEMA 7.17 · BLOCO, RAMPA E MOLA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 7, Problema 17.

## Enunciado

No alto de uma rampa inclinada a $45^\circ$, solta-se, a partir do repouso, um bloco de $m=10$ kg; entre o bloco e a rampa há atrito cinético de coeficiente $0{,}5$. A uma distância $d=2$ m desse ponto de partida, medida sobre a própria rampa, está fixada uma mola ideal de constante elástica $k=800$ N/m, sem massa e sem deformação inicial, que o bloco encontra em seu trajeto. Pergunta-se: (a) de quanto a mola chega a se comprimir, no máximo; (b) quanta energia o atrito dissipa entre a largada e essa compressão máxima, e que fração representa da energia potencial gravitacional perdida pelo bloco nesse percurso; (c) considerando agora um coeficiente de atrito estático de $0{,}8$ entre bloco e rampa, o que acontece com o bloco logo após o instante de compressão máxima.

## Solução

**(a)** Ao longo de $d + s$, peso menos atrito: $\ mg(\sin45^\circ - \mu_c\cos45^\circ) = 34{,}6$ N.

$$34{,}6\,(2 + s) = \tfrac12(800)s^2 \Rightarrow s = 0{,}46\ \text{m}$$

**(b)** $\ W_{at} = \mu_cmg\cos45^\circ\,(d + s) = 34{,}6(2{,}46) = 85$ J.

A energia potencial gravitacional diminui $mg(d+s)\sin45^\circ = 171$ J: o atrito dissipa **50%**; a outra metade fica na mola.

**(c)** Na compressão máxima a mola empurra com $ks = 369$ N plano acima; peso ao longo do plano mais atrito estático máximo somam no máximo $mg(\sin45^\circ + 0{,}8\cos45^\circ) = 125$ N. O bloco **não fica parado: volta a subir** o plano.

## Resultado

![Resultado](resultado.png)

```text
(a) s = 0.462 m; (b) Wd = 85.3 J de 170.6 J = 0.50; (c) ks = 369 N > 125 N
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
