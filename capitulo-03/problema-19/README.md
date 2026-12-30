# **PROBLEMA 3.19 · VELOCIDADE DEVIDA À TERRA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 3, Problema 19.

## Enunciado

Qual é o módulo da sua velocidade linear decorrente apenas da rotação diária da Terra sobre seu próprio eixo? E qual seria essa velocidade considerando somente a translação anual em torno do Sol, tratando a órbita terrestre como circular? Para ambas as situações, obtenha a aceleração centrípeta correspondente, em m/s², e indique-a também como fração percentual de $g$.

## Solução

**Hipótese:** você está em Belém (latitude 1,5° S, praticamente no equador): raio de giro $r = R_T\cos\varphi \approx 6{,}38\times10^{6}$ m. Dia sideral $T = 86\,164$ s.

**Rotação:** $v = 2\pi r/T = 465$ m/s $= 1674$ km/h; $\ a = v^2/r = 3{,}4\times10^{-2}$ m/s² $= 0{,}34\%$ de $g$.

**Translação:** $r = 1{,}496\times10^{11}$ m, $T = 1$ ano $= 3{,}156\times10^{7}$ s; $\ v = 2{,}98\times10^{4}$ m/s; $\ a = 5{,}9\times10^{-3}$ m/s² $= 0{,}06\%$ de $g$.

## Resultado

![Resultado](resultado.png)

```text
Rotação (Belém): v = 464.9 m/s, a = 3.390e-02 m/s² = 0.346% de g
Translação: v = 2.978e+04 m/s, a = 5.929e-03 m/s² = 0.061% de g
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
