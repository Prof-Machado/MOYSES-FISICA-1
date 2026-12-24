# **PROBLEMA 3.5 · SÃO PAULO, RIO E BELO HORIZONTE**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 3, Problema 5.

## Enunciado

Latitudes e longitudes: São Paulo 23°33' S, 46°39' O; Rio de Janeiro 22°53' S, 43°17' O; Belo Horizonte 19°55' S, 43°56' O. A partir desses dados: (a) calcule as distâncias entre as três cidades; (b) num sistema de coordenadas com origem em São Paulo e eixo das abscissas na direção São Paulo–Rio de Janeiro, obtenha o vetor posição de Belo Horizonte.

## Solução

**Método.** As cidades estão próximas: usamos um plano tangente (projeção local), com $R = 6371$ km e a latitude média $\bar\varphi$:

$$x = R\,\Delta\lambda\,\cos\bar\varphi\ \ (\text{leste}),\qquad y = R\,\Delta\varphi\ \ (\text{norte}),\qquad \text{ângulos em rad}$$

**(a)** Distâncias = módulo das diferenças (tabela).

**(b)** Gira-se o sistema para o eixo $x'$ apontar de SP para o RJ: se $\alpha$ é o ângulo de SP→RJ em relação ao leste,

$$x' = x\cos\alpha + y\sin\alpha,\qquad y' = -x\sin\alpha + y\cos\alpha$$

Resultado no código e na tabela.

> **Resposta do livro:** O livro dá SP–Rio 381 km, Rio–BH 337 km, SP–BH 504 km e BH a 504 km, 42° acima da direção SP→Rio. A distância real SP–Rio em linha reta é ≈ 360 km, próxima do valor obtido aqui.

## Resultado

![Resultado](resultado.png)

```text
(a) SP-RJ = 355 km
(a) SP-BH = 491 km
(a) RJ-BH = 337 km
(b) eixo SP->RJ a 12.1 graus do leste; r_BH = (358, 337) km, |r| = 491 km
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```
