# **PROBLEMA 9.19 · DISCOS NO COLCHÃO DE AR**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 9, Problema 19.

## Enunciado

Um disco de raio $a$, deslizando sem atrito num colchão de ar com velocidade $v$, colide com um disco idêntico em repouso, com parâmetro de choque $b$ (figura). (a) No referencial do CM, levando em conta que a força de contato no instante da colisão está dirigida segundo a linha que une os centros $O$ e $O'$, determine o ângulo $\chi$ de que se desviam os momentos dos dois discos. (b) Determine as direções e magnitudes das velocidades dos dois discos após a colisão, no laboratório.

## Solução

**(a)** No contato $OO' = 2a$, e a linha dos centros faz com $\mathbf v$ o ângulo $\alpha$ tal que $\sin\alpha = b/2a$. No CM a componente do momento ao longo de $OO'$ se inverte e a perpendicular se mantém (choque elástico): o momento é refletido, e

$$\chi = \pi - 2\alpha,\qquad \cos\frac{\chi}{2} = \frac{b}{2a}$$

**(b)** Massas iguais: no laboratório $\theta_1 = \chi/2$ e $\theta_2 = \pi/2 - \theta_1$:

$$\theta_1 = \frac{\pi}{2} - \alpha,\quad v_1 = v\cos\theta_1 = v\,\frac{b}{2a};\qquad \theta_2 = \alpha,\quad v_2 = v\sin\theta_1 = v\sqrt{1 - \frac{b^2}{4a^2}}$$

O disco atingido sai ao longo da linha dos centros.

> **Resposta do livro:** em (a) o livro escreve $\sin(\theta_1'/2) = b/2a$; com $b = 0$ (choque frontal) isso daria desvio nulo, quando os discos invertem o movimento no CM. A forma correta é com o cosseno, como acima; (b) coincide.

## Resultado

![Resultado](resultado.png)

```text
b = a: chi = 120.0 graus; theta1 = 60, theta2 = 30; v1 = 0,5 v; v2 = 0.866 v
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```
