# **PROBLEMA 11.4 · OS PATINADORES QUE DÃO AS MÃOS**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 11, Problema 4.

## Enunciado

Duas pessoas patinando, cada uma com $60$ kg, deslocam-se sobre uma pista de gelo praticamente sem atrito, em trajetórias retilíneas e paralelas separadas por $1{,}40$ m, aproximando-se uma da outra com velocidades de mesmo módulo ($5$ m/s) e sentidos opostos. (a) Obtenha o momento angular do par e mostre que seu valor não muda conforme o ponto escolhido para calculá-lo, permanecendo também constante ao longo do movimento. (b) No instante em que a distância entre as duas se reduz a $1{,}40$ m, elas esticam os braços, dão as mãos e o par inteiro passa a descrever uma rotação conjunta ao redor desse centro de massa comum. Determine a velocidade angular dessa rotação.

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

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
