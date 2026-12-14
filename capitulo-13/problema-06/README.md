# **PROBLEMA 13.6 · O BLOCO NA CUNHA ACELERADA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 13, Problema 6. Enunciado em paráfrase fiel.

## Enunciado

Um bloco de massa $m$ está em repouso sobre uma cunha de inclinação $\theta$. A cunha, inicialmente em repouso numa mesa horizontal, é posta em movimento com aceleração $A$ que cresce gradualmente, empurrando o bloco contra a rampa (figura). Sendo $\mu_e$ o coeficiente de atrito estático entre bloco e cunha, para que valor de $A$ o bloco começa a deslizar para cima?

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

## Como rodar

```bash
python solucao.py
```
