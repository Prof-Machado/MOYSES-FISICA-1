# **PROBLEMA 11.10 · FORÇA REPULSIVA EM 1/r³**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 11, Problema 10.

## Enunciado

Considere uma partícula de massa $m$ sujeita a uma força central puramente repulsiva, cujo módulo a uma distância $r$ do centro vale $F(r)=mA^2/r^3$, sendo $A$ uma constante. A partícula parte de uma distância muito grande, com velocidade de módulo $v_0$ e parâmetro de impacto $b$. (a) Obtenha, tomando $b$ e $v_0$ como variáveis, a forma do potencial efetivo $V_{ef}(r)$ que governa esse movimento. (b) Determine qual é, em termos desses mesmos parâmetros, o valor de $r_0$ para o qual a distância da partícula até o centro de forças passa por seu mínimo.

## Solução

$U(r) = \dfrac{mA^2}{2r^2}$ (pois $-dU/dr = mA^2/r^3$) e $l = mv_0b$.

**(a)** $$V_{ef} = \frac{mA^2}{2r^2} + \frac{mv_0^2b^2}{2r^2} = \frac{mv_0^2}{2r^2}\left(b^2 + \frac{A^2}{v_0^2}\right)$$

**(b)** $\tfrac{1}{2}mv_0^2 = V_{ef}(r_0)$:

$$r_0 = \sqrt{b^2 + \frac{A^2}{v_0^2}}$$

## Resultado

![Resultado](resultado.png)

```text
r0 = 1.0966; V_ef(r0) = 2.0000 = mv0²/2 = 2.0000
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
