# **PROBLEMA 9.1 · FORÇAS IMPULSIVAS**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 9, Problema 1.

## Enunciado

Calcule a magnitude (em kgf) da força impulsiva em cada caso: (a) num saque de tênis, a bola de 60 g sai a 40 m/s, com tempo de contato com a raquete da ordem de 0,005 s; (b) num pênalti, a bola de 450 g sai a 20 m/s, com duração do chute da ordem de 0,01 s; (c) uma pessoa de 80 kg pula de um muro de 2,5 m e cai em pé sem dobrar os joelhos, com impacto de 0,01 s (é melhor dobrar os joelhos!); (d) um carro de 1,5 tonelada, a 60 km/h, bate num muro, com choque de 0,1 s.

## Solução

Força média $\bar F = \Delta p/\Delta t$ (1 kgf = 9,8 N):

| caso | $\Delta p$ (kg·m/s) | $\Delta t$ (s) | $\bar F$ (N) | $\bar F$ (kgf) |
|---|---|---|---|---|
| (a) tênis | $0{,}06\times40 = 2{,}4$ | 0,005 | 480 | 49 |
| (b) pênalti | $0{,}45\times20 = 9$ | 0,01 | 900 | 92 |
| (c) salto ($v = \sqrt{2gh} = 7$ m/s) | $80\times7 = 560$ | 0,01 | $5{,}6\times10^{4}$ | $5{,}7\times10^{3}$ |
| (d) carro ($v = 16{,}7$ m/s) | $2{,}5\times10^{4}$ | 0,1 | $2{,}5\times10^{5}$ | $2{,}55\times10^{4}$ |

Em (c), dobrar os joelhos aumenta $\Delta t$ e reduz a força na mesma proporção.

## Resultado

![Resultado](resultado.png)

```text
(a) tênis: dp = 2.4, F = 480 N = 49 kgf
(b) pênalti: dp = 9.0, F = 900 N = 92 kgf
(c) salto: dp = 560.0, F = 56000 N = 5714 kgf
(d) carro: dp = 25000.0, F = 250000 N = 25510 kgf
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```
