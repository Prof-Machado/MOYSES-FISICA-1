# **PROBLEMA 2.8 · O SINAL AMARELO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 2, Problema 8.

## Enunciado

Um cruzamento com 15 m de largura tem seu sinal amarelo aceso por apenas 3 s. Nesse instante, um veículo encontra-se a 30 m da faixa, podendo acelerar no máximo a 3 m/s² ou ser freado a até 5 m/s². Determine a menor velocidade com que o carro, no momento em que o sinal muda, ainda consegue cruzar antes de fechar, e também a maior velocidade com que ele ainda é capaz de parar a tempo, sem invadir o cruzamento.

## Solução

(Tempo de reação desprezado, como no enunciado.)

**Atravessar no amarelo:** acelerando ao máximo, percorrer $30 + 15 = 45$ m em 3 s:

$$45 = v_0(3) + \tfrac12(3)(3)^2 \Rightarrow v_0 = \frac{45 - 13{,}5}{3} = 10{,}5\ \text{m/s} = 37{,}8\ \text{km/h}$$

**Parar antes do cruzamento:** frear a 5 m/s² em no máximo 30 m:

$$v_0^2 = 2(5)(30) \Rightarrow v_0 = \sqrt{300} = 17{,}3\ \text{m/s} = 62{,}4\ \text{km/h}$$

## Resultado

![Resultado](resultado.png)

```text
v mínima = 10.5 m/s = 37.8 km/h
v máxima = 17.3 m/s = 62.4 km/h
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
