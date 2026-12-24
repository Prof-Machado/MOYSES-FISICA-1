# **PROBLEMA 8.13 · O LANÇAMENTO DO SATURNO V**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 8, Problema 13.

## Enunciado

Num lançamento do foguete Saturno V (tabela da pág. 164 do livro), são queimadas 2100 toneladas de combustível em 2,5 min, gerando um empuxo de $3{,}4\times10^{7}$ N. A massa total do foguete com a carga é de 2800 toneladas. (a) Calcule a velocidade de escape do combustível. (b) Calcule a aceleração inicial do foguete na rampa de lançamento.

## Solução

**(a)** Empuxo $= \left\lvert\dfrac{dm}{dt}\right\rvert v_e$, com $\left\lvert\dfrac{dm}{dt}\right\rvert = \dfrac{2{,}1\times10^{6}}{150} = 1{,}4\times10^{4}$ kg/s:

$$v_e = \frac{3{,}4\times10^{7}}{1{,}4\times10^{4}} = 2{,}43\times10^{3}\ \text{m/s}$$

**(b)** Na rampa, empuxo contra o peso:

$$a = \frac{F}{M} - g = \frac{3{,}4\times10^{7}}{2{,}8\times10^{6}} - 9{,}8 = 2{,}34\ \text{m/s}^2$$

## Resultado

![Resultado](resultado.png)

```text
dm/dt = 14000 kg/s; (a) ve = 2429 m/s; (b) a = 2.343 m/s2
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```
