# **PROBLEMA 12.14 · A RODA QUE SOBE A RAMPA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 12, Problema 14.

## Enunciado

Um disco cilíndrico maciço e homogêneo, de massa $M$ e raio $R$, desloca-se rolando sem escorregar sobre um piso plano com rapidez $v$, até alcançar o pé de uma rampa de ângulo $\theta$; ele continua a subir essa rampa ainda rolando sem escorregar. Determine a que altura $h$, medida a partir do piso, chega o centro do disco antes de parar.

## Solução

Energia cinética de rolamento: $\ \tfrac{1}{2}Mv^2 + \tfrac{1}{2}\cdot\tfrac{1}{2}MR^2\dfrac{v^2}{R^2} = \tfrac{3}{4}Mv^2$. Rolando sem deslizar não há dissipação:

$$\tfrac{3}{4}Mv^2 = Mg\,(h - R) \Rightarrow h = R + \frac{3v^2}{4g}$$

(independente de $\theta$).

## Resultado

![Resultado](resultado.png)

```text
h = 1.524 m (centro sobe 1.224 m)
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
