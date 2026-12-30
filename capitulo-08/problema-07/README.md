# **PROBLEMA 8.7 · O GAFANHOTO NA FOLHA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 8, Problema 7.

## Enunciado

Um gafanhoto de massa $m = 1$ g está pousado na extremidade de uma folha de papel de massa $M = 4$ g e comprimento $30$ cm, apoiada e boiando livre num tanque cheio de líquido. A partir dessa extremidade, o gafanhoto salta com velocidade inicial $v = 4$ m/s, fazendo um ângulo $\theta$ com a horizontal, na direção da outra extremidade da folha. Desprezando a resistência da água ao movimento da folha, determine para quais valores de $\theta$ o gafanhoto, ao retornar ao nível da folha, ainda cai sobre ela.

## Solução

Momento horizontal (sem atrito com a água): $\ m v\cos\theta = M V \Rightarrow V = \tfrac{1}{4}v\cos\theta$, no sentido oposto.

Tempo de voo $T = 2v\sin\theta/g$. Deslocamento do gafanhoto **em relação à folha**:

$$\Delta x = (v\cos\theta + V)\,T = \frac{5}{4}\,\frac{v^2\sin2\theta}{g}$$

Cai sobre a folha se $\Delta x \le 0{,}30$ m:

$$\sin2\theta \le \frac{4\times0{,}30\times9{,}8}{5\times16} = 0{,}147 \Rightarrow \theta \le 4{,}23°\ \ \text{ou}\ \ \theta \ge 85{,}77°$$

## Resultado

![Resultado](resultado.png)

```text
theta < 4.23 ou theta > 85.77 graus
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
