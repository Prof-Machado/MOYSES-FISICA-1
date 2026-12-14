# **PROBLEMA 12.21 · A ESCADA NA PAREDE LISA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 12, Problema 21. Enunciado em paráfrase fiel.

## Enunciado

Uma escada uniforme de comprimento $l$ e massa $M$ apoia-se no chão, com coeficiente de atrito estático $\mu_e$, e encosta numa parede lisa, fazendo ângulo $\theta$ com a parede. Para que valores de $\theta$ a escada não escorrega?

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

## Como rodar

```bash
python solucao.py
```
