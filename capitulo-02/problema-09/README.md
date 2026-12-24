# **PROBLEMA 2.9 · ULTRAPASSAGEM SEGURA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 2, Problema 9.

## Enunciado

Numa rodovia de mão dupla, um carro está 15 m atrás de um caminhão (distância entre pontos médios), ambos a 80 km/h. O carro tem aceleração máxima de 3 m/s². O motorista quer ultrapassar o caminhão e voltar para sua mão 15 m adiante dele. No momento em que começa a ultrapassagem, avista um carro vindo em sentido oposto, também a 80 km/h. A que distância mínima precisa estar o outro carro para que a ultrapassagem seja segura?

## Solução

$v = 80\ \text{km/h} = 22{,}2\ \text{m/s}$. Em relação ao caminhão, o carro parte do repouso e precisa ganhar $15 + 15 = 30$ m:

$$\tfrac12(3)t^2 = 30 \Rightarrow t = \sqrt{20} = 4{,}47\ \text{s}$$

Nesse tempo, em relação à estrada:

$$x_{carro} = v t + 30 = 22{,}2(4{,}47) + 30 = 129{,}4\ \text{m},\qquad x_{outro} = v t = 99{,}4\ \text{m}$$

Os dois não podem se cruzar antes do fim da manobra:

$$D_{min} = 129{,}4 + 99{,}4 \approx 228{,}8\ \text{m}$$

## Resultado

![Resultado](resultado.png)

```text
t = 4.47 s
D mínima = 228.8 m
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```
