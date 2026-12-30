# **PROBLEMA 11.11 · O MOMENTO ANGULAR DA RODA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 11, Problema 11.

## Enunciado

Um carro de massa $M$ descreve, no sentido anti-horário, uma trajetória circular horizontal de raio $R$, mantendo velocidade escalar constante $v$. Tomando como referência o centro de massa de uma dessas rodas — que coincide com seu centro geométrico —, o vetor momento angular $\mathbf L'$ resulta do produto entre o momento de inércia $I$ da roda nesse eixo e a velocidade angular própria $\boldsymbol\omega$ com que ela gira sobre si mesma, isto é, $\mathbf L' = I\boldsymbol\omega$. Determine módulo, direção e sentido do momento angular interno (de rotação própria), do momento angular externo (orbital, associado ao movimento do centro da roda ao longo da pista) e do momento angular total da roda, tudo em termos de $v$, $R$, $M$, $a$ (o raio da roda) e $I$.

## Solução

**Interno.** Rolando sem deslizar, $\omega = v/a$; o eixo da roda é horizontal e radial. Pela regra da mão direita, com o carro andando para a frente e girando no sentido anti-horário, $\boldsymbol\omega$ aponta **para o centro da pista**:

$$\lvert\mathbf L'\rvert = \frac{Iv}{a}$$

**Orbital.** O CM da roda descreve um círculo de raio $R$ no sentido anti-horário (com $M$ a massa associada à roda, como na notação do enunciado): $MvR$, **vertical para cima**.

**Total.** As duas componentes são perpendiculares:

$$\lvert\mathbf L\rvert = v\sqrt{M^2R^2 + (I/a)^2}$$

inclinado de $\theta$ em relação à vertical, com $\tan\theta = I/(MRa)$, apontando para dentro da pista. Ao longo da volta, $\mathbf L$ descreve um cone de eixo vertical.

## Resultado

![Resultado](resultado.png)

```text
interno = 80.0; orbital = 20000; total = 20000.2; theta = 0.229 graus
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
