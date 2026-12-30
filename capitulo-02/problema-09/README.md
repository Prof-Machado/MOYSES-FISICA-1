# **PROBLEMA 2.9 · ULTRAPASSAGEM SEGURA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 2, Problema 9.

## Enunciado

Em uma via de mão dupla, um automóvel mantém-se a 15 m de distância (entre os pontos centrais dos veículos) atrás de um caminhão, trafegando ambos a 80 km/h, e o carro é capaz de acelerar no máximo a 3 m/s². O condutor pretende ultrapassar o caminhão e retornar à sua faixa deixando 15 m de folga à frente dele. Exatamente quando inicia a manobra, nota um veículo se aproximando em sentido contrário, também a 80 km/h. Qual deve ser, no mínimo, a distância desse veículo para que a ultrapassagem possa ser concluída com segurança?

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

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
