# **PROBLEMA 8.14 · O 3º ESTÁGIO DO SATURNO V**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 8, Problema 14.

## Enunciado

Com os dados da tabela da pág. 164 do livro, calcule, para o 3º estágio do sistema Saturno V–Apolo: (a) a velocidade de escape dos gases de combustão; (b) o incremento de velocidade produzido por esse estágio, na ausência de forças externas. A diferença entre o resultado e os valores da tabela pode ser atribuída a essas forças (gravidade e resistência atmosférica residuais).

## Solução

**Dados do 3º estágio:** combustível 105 000 kg queimado em 475 s; empuxo 90 000 kgf; massa total do estágio 115 000 kg; Apolo 23 000 kg.

**(a)** $\left\lvert\dfrac{dm}{dt}\right\rvert = \dfrac{105\,000}{475} = 221$ kg/s; empuxo $= 90\,000\times9{,}8 = 8{,}82\times10^{5}$ N

$$v_e = \frac{8{,}82\times10^{5}}{221} = 3{,}99\times10^{3}\ \text{m/s} \approx 4\ \text{km/s}$$

**(b)** Massa inicial $M_0 = 115\,000 + 23\,000 = 138\,000$ kg; final $M_f = 33\,000$ kg.

$$\Delta v = v_e\ln\frac{M_0}{M_f} = 3990\times\ln\frac{138}{33} = 5{,}71\ \text{km/s} \approx 2{,}06\times10^{4}\ \text{km/h}$$

A tabela indica de 24 000 a 40 000 km/h ($1{,}6\times10^{4}$ km/h); a diferença vem da gravidade e do arrasto residual.

## Resultado

![Resultado](resultado.png)

```text
dm/dt = 221.1 kg/s; (a) ve = 3990 m/s; (b) dv = 5709 m/s = 20551 km/h
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```
