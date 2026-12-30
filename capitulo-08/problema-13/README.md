# **PROBLEMA 8.13 · O LANÇAMENTO DO SATURNO V**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 8, Problema 13.

## Enunciado

Considere o lançamento do foguete Saturno V: em $2{,}5$ minutos de queima consomem-se $2100$ toneladas de combustível, o que produz um empuxo constante $F = 3{,}4\times10^{7}$ N, enquanto a massa total do conjunto (foguete e carga), no momento da decolagem, é de $2800$ toneladas. A partir desses dados, obtenha: (a) a velocidade com que os gases de combustão escapam em relação ao foguete; (b) a aceleração do foguete no instante em que ele deixa a rampa de lançamento.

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

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
