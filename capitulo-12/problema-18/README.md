# **PROBLEMA 12.18 · A PRECESSÃO DO GIROSCÓPIO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 12, Problema 18.

## Enunciado

Um giroscópio tem um disco de raio 5 cm montado no ponto médio de uma haste de 10 cm, de massa desprezível, girando a 1500 rpm ao redor de seu próprio eixo. Apoia-se uma das pontas da haste num suporte, deixando o eixo na horizontal. Determine, em rpm, a taxa de precessão angular $\Omega$ desse giroscópio.

## Solução

> **Observação:** o enunciado não dá a massa $M$ do disco. Como ela se cancela na fórmula de $\Omega$ (ver abaixo), o resultado é obtido sem precisar desse dado.

Torque do peso em torno do apoio: $Mg\,l$, com $l = 5$ cm a distância do apoio ao centro de massa do disco (metade da haste); momento angular de spin $I\omega = \tfrac{1}{2}MR^2\omega$. Para precessão rápida, $\tau = \Omega L$:

$$\Omega = \frac{Mgl}{\frac{1}{2}MR^2\omega} = \frac{2gl}{R^2\omega} = \frac{2\times9{,}8\times0{,}05}{0{,}05^2\times157{,}1} = 2{,}50\ \text{rad/s} = 23{,}8\ \text{rpm}$$

## Resultado

![Resultado](resultado.png)

```text
omega = 157.08 rad/s; Omega = 2.496 rad/s = 23.8 rpm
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
