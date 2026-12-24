# **PROBLEMA 8.3 · O RECUO DO CANHÃO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 8, Problema 3.

## Enunciado

Um canhão montado sobre uma carreta, apontado a 30° acima da horizontal, dispara uma bala de 50 kg com velocidade de 300 m/s na boca do canhão. A massa total do canhão com a carreta é de 5 toneladas. (a) Calcule a velocidade inicial de recuo da carreta. (b) Se o coeficiente de atrito cinético é 0,7, que distância a carreta recua?

## Solução

**(a)** Só o momento horizontal se conserva (o solo absorve o vertical):

$$MV = mv\cos30° \Rightarrow V = \frac{50\times300\times0{,}866}{5000} = 2{,}6\ \text{m/s}$$

**(b)** O atrito freia a carreta com $a = \mu_cg$:

$$d = \frac{V^2}{2\mu_cg} = \frac{2{,}6^2}{2\times0{,}7\times9{,}8} = 0{,}49\ \text{m}$$

## Resultado

![Resultado](resultado.png)

```text
(a) V = 2.598 m/s; (b) d = 0.492 m
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```
