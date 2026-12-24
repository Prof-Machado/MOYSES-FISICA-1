# **PROBLEMA 9.10 · O CREME DE LEITE NA BALANÇA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 9, Problema 10.

## Enunciado

Um balconista, para atender um cliente que pediu 200 g de creme de leite, põe o recipiente vazio sobre uma balança de mola, acerta o zero e despeja o creme no recipiente de uma altura de 75 cm. Depois de 2 s, com a balança marcando 200 g, ele retira depressa o recipiente da balança. Quanto creme o cliente realmente leva?

## Solução

O filete chega ao recipiente com $v = \sqrt{2gh} = 3{,}83$ m/s. Com vazão $\dot m$, além do peso do creme já depositado, $mg$, a balança recebe a força de frear o filete, $\dot m\,v$:

$$\text{leitura} = m + \frac{\dot m\,v}{g}$$

Contando os 2 s a partir do momento em que o creme começa a cair no recipiente, $m = 2\dot m$:

$$\dot m\left(2 + \frac{3{,}83}{9{,}8}\right) = 200\ \text{g} \Rightarrow \dot m = 83{,}6\ \text{g/s}$$

$$m = 2\dot m \approx 167\ \text{g}$$

O cliente leva cerca de **33 g a menos** do que pediu.

## Resultado

![Resultado](resultado.png)

```text
v = 3.834 m/s; vazão = 83.64 g/s; creme = 167.3 g
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```
