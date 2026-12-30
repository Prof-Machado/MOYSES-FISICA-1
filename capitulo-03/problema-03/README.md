# **PROBLEMA 3.3 · LIMITES DA SOMA DE DOIS VETORES**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 3, Problema 3.

## Enunciado

Prove que, para quaisquer vetores $\mathbf a$ e $\mathbf b$, o módulo da soma dos dois fica restrito ao intervalo $\big||\mathbf a| - |\mathbf b|\big| \le |\mathbf a + \mathbf b| \le |\mathbf a| + |\mathbf b|$, e identifique as configurações geométricas em que cada fronteira dessa desigualdade é efetivamente alcançada.

## Solução

Com $\theta$ o ângulo entre $\mathbf a$ e $\mathbf b$ (lei dos cossenos):

$$|\mathbf a+\mathbf b|^2 = a^2 + b^2 + 2ab\cos\theta$$

Como $-1 \le \cos\theta \le 1$:

$$(a-b)^2 = a^2+b^2-2ab \;\le\; |\mathbf a+\mathbf b|^2 \;\le\; a^2+b^2+2ab = (a+b)^2$$

Tirando a raiz (tudo é $\ge 0$): $\ |a-b| \le |\mathbf a+\mathbf b| \le a+b\ \ \blacksquare$

**Extremos:** máximo $a+b$ quando $\theta = 0$ (vetores paralelos, mesmo sentido); mínimo $|a-b|$ quando $\theta = 180^\circ$ (sentidos opostos).

## Resultado

![Resultado](resultado.png)

```text
theta =   0.0 graus: |a+b| = 5.000  (entre 1.0 e 5.0)
theta =  30.0 graus: |a+b| = 4.837  (entre 1.0 e 5.0)
theta =  60.0 graus: |a+b| = 4.359  (entre 1.0 e 5.0)
theta =  90.0 graus: |a+b| = 3.606  (entre 1.0 e 5.0)
theta = 120.0 graus: |a+b| = 2.646  (entre 1.0 e 5.0)
theta = 150.0 graus: |a+b| = 1.615  (entre 1.0 e 5.0)
theta = 180.0 graus: |a+b| = 1.000  (entre 1.0 e 5.0)
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
