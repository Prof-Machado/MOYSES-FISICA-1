# **PROBLEMA 5.14 · BLOQUINHO SOBRE A PRANCHA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 5, Problema 14.

## Enunciado

Um bloquinho de 100 g está sobre a extremidade de uma prancha de 2 m e 0,5 kg; entre bloquinho e prancha os coeficientes de atrito valem 0,4 (estático) e 0,35 (cinético), e a prancha repousa sobre uma mesa horizontal sem atrito. Qual a maior força que se pode aplicar na outra ponta da prancha sem que o bloquinho deslize sobre ela? Aplicando, em vez disso, uma força de 3 N, em quanto tempo o bloquinho cai da prancha?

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

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
