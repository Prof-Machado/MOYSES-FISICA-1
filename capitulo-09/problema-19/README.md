# **PROBLEMA 9.19 · DISCOS NO COLCHÃO DE AR**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 9, Problema 19.

## Enunciado

Deslizando sem atrito sobre uma mesa de ar, um disco de formato circular e raio $a$, movendo-se com rapidez $v$, atinge outro disco igual que está parado; a distância perpendicular entre a trajetória do primeiro disco e o centro do segundo (parâmetro de impacto) vale $b$ (ver figura, Seç. 9.6). (a) Analisando o choque no referencial do centro de massa, e sabendo que, no instante do contato, a força entre os discos atua ao longo da reta que liga seus centros $O$ e $O'$, obtenha o ângulo $\chi$ pelo qual se desviam os momentos de ambos os discos nesse referencial. (b) Obtenha, agora no laboratório, as direções e os módulos das velocidades finais dos dois discos.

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

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
