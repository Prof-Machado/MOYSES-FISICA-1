# **PROBLEMA 12.21 · A ESCADA NA PAREDE LISA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 12, Problema 21.

## Enunciado

Uma escada homogênea, massa $M$ e comprimento $l$, tem o pé apoiado num piso com atrito estático $\mu_e$ e a ponta superior recostada contra uma parede sem atrito, formando ângulo $\theta$ com essa parede. Em que faixa de $\theta$ a escada permanece em equilíbrio, sem deslizar?

## Solução

Forças: peso $Mg$ no meio, normal do chão $N = Mg$, atrito $f$ no pé, normal da parede $N_p = f$. Torques em relação ao pé:

$$N_p\,l\cos\theta = Mg\,\frac{l}{2}\sin\theta \Rightarrow f = \frac{Mg}{2}\tan\theta$$

Sem escorregar, $f \le \mu_eMg$:

$$\tan\theta \le 2\mu_e$$

## Resultado

![Resultado](resultado.png)

```text
mu = 0.4: theta máximo = 38.7 graus com a parede
```

## Dossiê completo (LaTeX)

- [solucao.pdf](SOLUÇÃO/solucao.pdf)
- [solucao.tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
