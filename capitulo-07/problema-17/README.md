# **PROBLEMA 7.17 · BLOCO, RAMPA E MOLA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 7, Problema 17.

## Enunciado

Um bloco de massa $m = 10$ kg é solto do repouso no alto de um plano inclinado de 45°, com coeficiente de atrito cinético 0,5. Depois de percorrer $d = 2$ m ao longo do plano, colide com uma mola de constante $k = 800$ N/m e massa desprezível, inicialmente relaxada. (a) Qual é a compressão sofrida pela mola? (b) Qual é a energia dissipada pelo atrito no trajeto do alto do plano até a compressão máxima? Que fração ela representa da variação total de energia potencial (gravitacional) no trajeto? (c) Se o coeficiente de atrito estático com o plano é 0,8, o que acontece com o bloco depois de comprimir a mola?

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

## Como rodar

```bash
python solucao.py
```
