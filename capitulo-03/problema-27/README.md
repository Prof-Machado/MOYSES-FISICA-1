# **PROBLEMA 3.27 · ATRAVESSANDO O RIO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 3, Problema 27.

## Enunciado

Com 1 km de largura e correnteza de 1,5 km/h, um rio é atravessado de barco por um homem que rema com rapidez de 2,5 km/h relativa à água. (a) Determine o menor tempo possível para a travessia e o local de desembarque correspondente. (b) Agora, supondo que ele deseje alcançar exatamente o ponto da outra margem situado em frente ao de partida, compare duas estratégias: apontar o barco diretamente para esse destino, compensando a correnteza, ou remar perpendicularmente à margem e depois voltar a pé pela distância que a correnteza o desviou, caminhando a 6 km/h. Qual escolha resulta em menor tempo total, e qual é esse tempo?

## Solução

**(a)** Tempo mínimo: remar perpendicular à margem.
$$t = \frac{1}{2{,}5} = 0{,}4\ \text{h} = 24\ \text{min},\qquad \text{arrastado } 1{,}5(0{,}4) = 0{,}6\ \text{km rio abaixo}$$

**(b)** Opção 1, direto: o barco aponta rio acima e a componente que atravessa vale $\sqrt{2{,}5^2 - 1{,}5^2} = 2$ km/h:
$$t_1 = 1/2 = 0{,}5\ \text{h} = 30\ \text{min}$$

Opção 2, remar e caminhar: $24\ \text{min} + 0{,}6/6\ \text{h} = 24 + 6 = 30$ min.

As duas levam **30 min**: nenhuma é mais vantajosa.

## Resultado

![Resultado](resultado.png)

```text
(a) 24 min, 600 m rio abaixo
(b) direto 30 min; remar e andar 30 min
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
