# **PROBLEMA 2.16 · O FOGUETE METEOROLÓGICO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 2, Problema 16.

## Enunciado

Um foguete para pesquisas meteorológicas é lançado verticalmente para cima. O combustível, que lhe imprime uma aceleração de 1,5 $g$ durante a queima, esgota-se após 1/2 min. (a) Qual seria a altitude máxima atingida, desprezando a resistência do ar? (b) Com que velocidade (em m/s e km/h) e depois de quanto tempo ele voltaria a atingir o solo?

## Solução

**Queima** ($a = 1{,}5g = 14{,}7\ \text{m/s}^2$, 30 s):

$$v_1 = 14{,}7(30) = 441\ \text{m/s},\qquad h_1 = \tfrac12(14{,}7)(30)^2 = 6615\ \text{m}$$

**(a) Subida livre** até parar:

$$h_{max} = h_1 + \frac{v_1^2}{2g} = 6615 + 9922{,}5 \approx 16{,}5\ \text{km}$$

**(b) Queda** a partir do repouso em $h_{max}$:

$$v = \sqrt{2g\,h_{max}} = 569\ \text{m/s} = 2{,}05\times10^{3}\ \text{km/h}$$

$$t = 30 + \frac{v_1}{g} + \sqrt{\frac{2h_{max}}{g}} = 30 + 45 + 58{,}1 \approx 133\ \text{s}$$

## Resultado

![Resultado](resultado.png)

```text
fim da queima: v1 = 441 m/s, h1 = 6615 m
(a) h max = 16538 m
(b) v = 569 m/s = 2050 km/h, t = 133 s
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```
