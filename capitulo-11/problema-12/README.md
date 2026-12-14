# **PROBLEMA 11.12 · O PÊNDULO CÔNICO PUXADO PELO ORIFÍCIO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 11, Problema 12. Enunciado em paráfrase fiel.

## Enunciado

Uma bolinha presa a um fio de massa desprezível gira em torno de um eixo vertical com velocidade escalar constante, a $d = 0{,}5$ m do eixo, com o fio fazendo $\theta = 30°$ com a vertical. O fio passa sem atrito por um orifício $O$ numa placa e é puxado lentamente para cima até $\theta = 60°$. (a) Que comprimento de fio foi puxado? (b) De que fator variou a velocidade de rotação?

## Solução

Pêndulo cônico de comprimento $L$: $\ \omega^2 = \dfrac{g}{L\cos\theta}$, raio $d = L\sin\theta$. A tração passa pelo eixo e o peso é vertical: o momento angular em torno do eixo, $m\omega d^2$, se conserva.

$$\omega d^2 = \sqrt{g}\,\frac{L^{3/2}\sin^2\theta}{\sqrt{\cos\theta}} = \text{const.}$$

Inicial: $L_1 = 0{,}5/\sin30° = 1$ m. Final ($\theta = 60°$):

$$L_2^{3/2} = L_1^{3/2}\,\frac{\sin^230°/\sqrt{\cos30°}}{\sin^260°/\sqrt{\cos60°}} \Rightarrow L_2 = 0{,}40\ \text{m}$$

**(a)** Foram puxados $1 - 0{,}40 = 0{,}6$ m.

**(b)** A velocidade da bolinha, $v = \omega d$, aumenta por um fator $1{,}44$; a velocidade angular, $\omega_2/\omega_1 = \sqrt{\dfrac{L_1\cos30°}{L_2\cos60°}} = 2{,}08$.

## Resultado

![Resultado](resultado.png)

```text
L2 = 0.4003 m; puxado = 0.600 m; omega2/omega1 = 2.080; v2/v1 = 1.442; l conservado: 0.8410 = 0.8410
```

## Como rodar

```bash
python solucao.py
```
