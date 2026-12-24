# **PROBLEMA 2.8 · O SINAL AMARELO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 2, Problema 8.

## Enunciado

O sinal amarelo de um cruzamento fica ligado durante 3 s. A largura do cruzamento é de 15 m. Um carro está a 30 m do cruzamento quando o sinal muda para amarelo; sua aceleração máxima é de 3 m/s² e ele pode ser freado a 5 m/s². Que velocidade mínima o carro precisa ter na mudança para o amarelo para atravessar ainda no amarelo? Qual é a velocidade máxima que ainda lhe permite parar antes de atingir o cruzamento?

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

## Como rodar

```bash
python solucao.py
```
