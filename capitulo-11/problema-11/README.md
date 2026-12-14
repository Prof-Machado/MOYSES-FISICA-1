# **PROBLEMA 11.11 · O MOMENTO ANGULAR DA RODA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 11, Problema 11. Enunciado em paráfrase fiel.

## Enunciado

Um automóvel de massa $M$ percorre, em sentido anti-horário, uma pista circular horizontal de raio $R$, com velocidade escalar $v$ constante. O momento angular de uma roda em relação ao seu centro de massa é $\mathbf L' = I\boldsymbol\omega$, com $\boldsymbol\omega$ a velocidade angular da roda e $I$ o momento de inércia em relação ao CM (o centro da roda). Determine, em módulo, direção e sentido, os momentos angulares interno, externo (orbital) e total da roda, em função de $M$, $R$, $v$, $I$ e do raio $a$ da roda.

## Solução

**Interno.** Rolando sem deslizar, $\omega = v/a$; o eixo da roda é horizontal e radial. Pela regra da mão direita, com o carro andando para a frente e girando no sentido anti-horário, $\boldsymbol\omega$ aponta **para o centro da pista**:

$$\lvert\mathbf L'\rvert = \frac{Iv}{a}$$

**Orbital.** O CM da roda descreve um círculo de raio $R$ no sentido anti-horário (com $M$ a massa associada à roda, como na notação do enunciado): $MvR$, **vertical para cima**.

**Total.** As duas componentes são perpendiculares:

$$\lvert\mathbf L\rvert = v\sqrt{M^2R^2 + (I/a)^2}$$

inclinado de $\theta$ em relação à vertical, com $\tan\theta = I/(MRa)$, apontando para dentro da pista. Ao longo da volta, $\mathbf L$ descreve um cone de eixo vertical.

## Resultado

![Resultado](resultado.png)

```text
interno = 80.0; orbital = 20000; total = 20000.2; theta = 0.229 graus
```

## Como rodar

```bash
python solucao.py
```
