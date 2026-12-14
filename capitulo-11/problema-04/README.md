# **PROBLEMA 11.4 · OS PATINADORES QUE DÃO AS MÃOS**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 11, Problema 4. Enunciado em paráfrase fiel.

## Enunciado

Dois patinadores de 60 kg deslizam sem atrito sobre o gelo e se aproximam com velocidades iguais e opostas de 5 m/s, ao longo de retas paralelas separadas por 1,40 m. (a) Calcule o vetor momento angular do sistema e mostre que é o mesmo em relação a qualquer ponto e se conserva. (b) Quando chegam a 1,40 m um do outro, estendem os braços e dão-se as mãos, passando a girar em torno do CM comum. Calcule a velocidade angular.

## Solução

**(a)** Cada patinador está a 0,70 m do CM, com velocidade perpendicular a essa distância:

$$L = 2\times60\times5\times0{,}70 = 420\ \text{kg·m}^2/\text{s}$$

perpendicular ao plano da pista. O momento total é nulo, logo $\mathbf L$ não depende do ponto: $\mathbf L_{O'} = \mathbf L_O - \overrightarrow{OO'}\times\mathbf P = \mathbf L_O$. Sem torques externos, $\mathbf L$ se conserva.

**(b)** $\ L = I\omega$ com $I = 2\times60\times0{,}70^2 = 58{,}8$ kg·m²:

$$\omega = \frac{420}{58{,}8} = 7{,}1\ \text{rad/s}$$

## Resultado

![Resultado](resultado.png)

```text
L em relação a [0. 0. 0.] = [   0.    0. -420.]
L em relação a [ 3. -2.  0.] = [   0.    0. -420.]
I = 58.8; omega = 7.14 rad/s
```

## Como rodar

```bash
python solucao.py
```
