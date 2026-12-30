# **PROBLEMA 12.22 · ATÉ ONDE SOBE O HOMEM NA ESCADA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 12, Problema 22.

## Enunciado

Retomando a escada do problema 21, até que distância $d$, medida ao longo dela a partir da base, uma pessoa de massa $m$ pode caminhar sem que o conjunto perca o equilíbrio e escorregue?

## Solução

Agora $N = (M + m)g$. Torques em relação ao pé, com o homem a uma distância $d$ do pé:

$$f\,l\cos\theta = Mg\frac{l}{2}\sin\theta + mg\,d\sin\theta$$

Com $f \le \mu_e(M + m)g$:

$$d \le \frac{M}{m}\,l\left[\mu_e\cot\theta\left(1 + \frac{m}{M}\right) - \frac{1}{2}\right]$$

(se o resultado passar de $l$, ele chega ao topo).

## Resultado

![Resultado](resultado.png)

```text
d = 3.717 m; atrito necessário = 36.000 = mu(M+m) = 36.000 (em unidades de g)
```

## Dossiê completo (LaTeX)

- [solucao.pdf](SOLUÇÃO/solucao.pdf)
- [solucao.tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
