# **PROBLEMA 11.2 · DIPOLO NUM CAMPO UNIFORME**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 11, Problema 2.

## Enunciado

Chama-se dipolo elétrico o conjunto formado por duas cargas pontuais de mesmo valor absoluto e sinais opostos, $+q$ e $-q$, afastadas uma da outra por um vetor $\mathbf d$ (apontando de $-q$ para $+q$). Associa-se a esse par o momento de dipolo $\mathbf p = q\mathbf d$. Suponha o dipolo imerso num campo elétrico uniforme $\mathbf E$. (a) Verifique que a força total exercida sobre o dipolo se anula, embora exista um torque líquido, dado por $\boldsymbol\tau = \mathbf p\times\mathbf E$, qualquer que seja o ponto escolhido para calculá-lo. (b) Obtenha a expressão $U = -\mathbf p\cdot\mathbf E$ para a energia potencial do dipolo nesse campo e indique as posições de equilíbrio estável e instável.

## Solução

**(a)** $\ \mathbf F = q\mathbf E - q\mathbf E = 0$. Torque em relação a um ponto qualquer:

$$\boldsymbol\tau = \mathbf r_+\times q\mathbf E + \mathbf r_-\times(-q\mathbf E) = q(\mathbf r_+ - \mathbf r_-)\times\mathbf E = \mathbf p\times\mathbf E$$

(independe do ponto porque a força resultante é nula).

**(b)** Campo uniforme: potencial $V = -\mathbf E\cdot\mathbf r$.

$$U = qV(\mathbf r_+) - qV(\mathbf r_-) = -q\,\mathbf E\cdot(\mathbf r_+ - \mathbf r_-) = -\mathbf p\cdot\mathbf E = -pE\cos\theta$$

Mínimo em $\theta = 0$: **estável com $\mathbf p$ paralelo a $\mathbf E$**; máximo em $\theta = \pi$: **instável com $\mathbf p$ antiparalelo**.

## Resultado

![Resultado](resultado.png)

```text
torque em theta = 90 graus: p E sin = 1; U(0) = -1 (mínimo), U(pi) = +1 (máximo)
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
