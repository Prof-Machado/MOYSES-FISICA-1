# **PROBLEMA 5.14 · BLOQUINHO SOBRE A PRANCHA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 5, Problema 14.

## Enunciado

Um bloquinho de 100 g está numa extremidade de uma prancha de 2 m e 0,5 kg. Os coeficientes de atrito estático e cinético entre bloquinho e prancha são 0,4 e 0,35. A prancha está sobre uma mesa horizontal lisa (atrito desprezível). Com que força máxima podemos empurrar a outra extremidade da prancha para que o bloquinho não deslize sobre ela? Se empurrarmos com 3 N, depois de quanto tempo o bloquinho cairá da prancha?

## Solução

**Sem deslizar:** o atrito estático é a única força horizontal no bloquinho, então $a \le \mu_e g = 3{,}92$ m/s²:

$$F_{max} = (M + m)\,\mu_e g = 0{,}6\times3{,}92 = 2{,}35\ \text{N}$$

**Com 3 N** (> 2,35 N) há deslizamento:

$$a_b = \mu_c g = 3{,}43\ \text{m/s}^2,\qquad a_p = \frac{F - \mu_c mg}{M} = \frac{3 - 0{,}343}{0{,}5} = 5{,}31\ \text{m/s}^2$$

O bloquinho, na extremidade da frente, escorrega para trás em relação à prancha com $a_p - a_b = 1{,}88$ m/s² e percorre os 2 m em

$$t = \sqrt{\frac{2(2)}{1{,}88}} = 1{,}46\ \text{s}$$

## Resultado

![Resultado](resultado.png)

```text
Fmax = 2.352 N; ab = 3.43, ap = 5.31 m/s²; t = 1.46 s
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```
