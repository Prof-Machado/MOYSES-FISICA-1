# **PROBLEMA 5.13 · BLOCO NA PRANCHA INCLINADA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 5, Problema 13.

## Enunciado

Uma extremidade de uma prancha de 2 m, com um bloco apoiado nela, é erguida devagar; o bloco passa a escorregar quando essa ponta atinge 1,03 m de altura, e nesse momento ele gasta 2,2 s para chegar à outra extremidade (que ficou no chão). Determine os coeficientes de atrito estático e cinético entre bloco e prancha.

## Solução

$\sin\theta = 1{,}03/2 = 0{,}515$, $\ \theta = 31{,}0^\circ$.

**Estático:** começa a escorregar quando $\mu_e = \tan\theta = 0{,}60$.

**Cinético:** percorre 2 m em 2,2 s a partir do repouso: $a = 2(2)/2{,}2^2 = 0{,}826$ m/s².

$$a = g(\sin\theta - \mu_c\cos\theta) \Rightarrow \mu_c = \frac{\sin\theta - a/g}{\cos\theta} = \frac{0{,}515 - 0{,}084}{0{,}857} = 0{,}50$$

## Resultado

![Resultado](resultado.png)

```text
theta = 31.0 graus; mu_e = 0.601; a = 0.8264; mu_c = 0.502
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
