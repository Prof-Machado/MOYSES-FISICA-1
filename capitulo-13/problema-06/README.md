# **PROBLEMA 13.6 · O BLOCO NA CUNHA ACELERADA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 13, Problema 6.

## Enunciado

Um bloco de massa $m$ repousa sobre a face inclinada de uma cunha, que faz um ângulo $\theta$ com a horizontal. Essa cunha, parada sobre uma mesa plana, passa a se mover com uma aceleração cujo módulo $A$ vai sendo aumentado pouco a pouco. Sendo $\mu_e$ o coeficiente estático de atrito entre essas duas superfícies, qual deve ser o módulo mínimo de $A$ capaz de fazer o bloco começar a escorregar rampa acima?

## Solução

No referencial da cunha atua no bloco a força de inércia $mA$ horizontal, contra a rampa. No limiar de subir, o atrito ($\mu_eN$) aponta rampa abaixo:

$$N = mg\cos\theta + mA\sin\theta,\qquad mA\cos\theta = mg\sin\theta + \mu_eN$$

$$A = g\,\frac{\tan\theta + \mu_e}{1 - \mu_e\tan\theta}$$

Se $\mu_e\tan\theta \geq 1$, o bloco nunca sobe.

## Resultado

![Resultado](resultado.png)

```text
theta = 30, mu = 0,2: A = 8.61 m/s²
```

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```

## Dossiê completo (LaTeX)

[`SOLUÇÃO/solucao.pdf`](SOLUÇÃO/solucao.pdf) · [`SOLUÇÃO/solucao.tex`](SOLUÇÃO/solucao.tex)
