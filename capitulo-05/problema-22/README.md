# **PROBLEMA 5.22 · PRÓTONS NO CAMPO MAGNÉTICO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 5, Problema 22.

## Enunciado

Um feixe de prótons, movendo-se ao longo do eixo $Ox$ com velocidade de $10^{6}$ m/s, penetra numa região com campo magnético uniforme de 100 gauss dirigido ao longo de $Oz$. Calcule a deflexão do feixe na direção $y$ depois de penetrar 50 cm ao longo da direção $x$ na região do campo.

## Solução

$B = 100$ G $= 0{,}01$ T. Órbita circular de raio

$$r = \frac{m_pv}{eB} = \frac{1{,}67\times10^{-27}\times10^{6}}{1{,}60\times10^{-19}\times0{,}01} = 1{,}04\ \text{m}$$

Força $e\,\vec v\times\vec B = ev B\,(\hat x\times\hat z) = -evB\,\hat y$: o feixe curva para $-y$. Depois de avançar $x = 0{,}5$ m:

$$|\Delta y| = r - \sqrt{r^2 - x^2} = 1{,}044 - 0{,}917 = 0{,}127\ \text{m} \approx 12{,}7\ \text{cm}$$

## Resultado

![Resultado](resultado.png)

```text
r = 1.0443 m; deflexão em x = 0,5 m: -12.75 cm
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```
