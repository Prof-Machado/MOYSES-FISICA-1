# **PROBLEMA 12.2 · PLACA RETANGULAR E DISCO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 12, Problema 2.

## Enunciado

Usando o resultado do problema anterior, obtenha dois momentos de inércia: (a) o de uma chapa retangular homogênea (massa $M$, lados $a$ e $b$) girando em torno do eixo normal ao seu plano pelo centro geométrico; (b) o de um disco homogêneo (massa $M$, raio $R$) girando em torno de uma linha diametral.

## Solução

**(a)** Em relação aos eixos do plano pelo centro, a placa é como uma barra: $I_x = \tfrac{1}{12}Mb^2$, $I_y = \tfrac{1}{12}Ma^2$.

$$I_z = \tfrac{1}{12}M(a^2 + b^2)$$

**(b)** Por simetria $I_x = I_y$, e $I_z = \tfrac{1}{2}MR^2$:

$$I_{diâm} = \tfrac{1}{2}I_z = \tfrac{1}{4}MR^2$$

> **Resposta do livro:** em (a) o livro imprime $\tfrac{1}{2}M(a^2 + b^2)$, provavelmente $\tfrac{1}{12}$ com o "1" do 12 perdido na impressão (para um quadrado de lado $a$ isso daria $Ma^2$, mais do que o momento de inércia de toda a massa no canto).

## Resultado

![Resultado](resultado.png)

```text
(a) placa: I/M = 0.4174; (a²+b²)/12 = 0.4167
(b) disco: I_diam/M = 0.2500; R²/4 = 0.2500
```

## Dossiê completo (LaTeX)

Derivação completa, em formato acadêmico: [SOLUÇÃO/solucao.tex](SOLUÇÃO/solucao.tex) · [SOLUÇÃO/solucao.pdf](SOLUÇÃO/solucao.pdf)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
