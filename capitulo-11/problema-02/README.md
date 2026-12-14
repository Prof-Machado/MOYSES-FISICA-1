# **PROBLEMA 11.2 · DIPOLO NUM CAMPO UNIFORME**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 11, Problema 2. Enunciado em paráfrase fiel.

## Enunciado

Um dipolo elétrico é um par de cargas $+q$ e $-q$ separadas por $d$; seu momento de dipolo é $\mathbf p = q\mathbf d$, com $\mathbf d$ apontando de $-q$ para $+q$. O dipolo está num campo elétrico uniforme $\mathbf E$. (a) Mostre que a resultante das forças é nula, mas o torque resultante é $\boldsymbol\tau = \mathbf p\times\mathbf E$ (em relação a qualquer ponto). (b) Mostre que a energia potencial do dipolo no campo é $U = -\mathbf p\cdot\mathbf E$. Identifique os equilíbrios estável e instável.

## Solução

**(a)** $\ \mathbf F = q\mathbf E - q\mathbf E = 0$. Torque em relação a um ponto qualquer:

$$\boldsymbol\tau = \mathbf r_+\times q\mathbf E + \mathbf r_-\times(-q\mathbf E) = q(\mathbf r_+ - \mathbf r_-)\times\mathbf E = \mathbf p\times\mathbf E$$

(independe do ponto porque a força resultante é nula).

**(b)** Campo uniforme: potencial $V = -\mathbf E\cdot\mathbf r$.

$$U = qV(\mathbf r_+) - qV(\mathbf r_-) = -q\,\mathbf E\cdot(\mathbf r_+ - \mathbf r_-) = -\mathbf p\cdot\mathbf E = -pE\cos\theta$$

Mínimo em $\theta = 0$: **estável com $\mathbf p$ paralelo a $\mathbf E$**; máximo em $\theta = \pi$: **instável com $\mathbf p$ antiparalelo**.

## Resultado

![Resultado](resultado.png)

```text
torque em theta = 90 graus: p E sin = 1; U(0) = -1 (mínimo), U(pi) = +1 (máximo)
```

## Como rodar

```bash
python solucao.py
```
