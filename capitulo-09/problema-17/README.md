# **PROBLEMA 9.17 · A REAÇÃO d + d → p + t**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 9, Problema 17.

## Enunciado

Considere a reação $d + d \to p + t$, com fator $Q$ igual a 4 MeV (Seç. 9.7): um feixe de dêuterons com 3 MeV atinge um alvo de dêuterons parados. Adote $m_p = 1$ u.m.a., $m_d = 2$ u.m.a. e $m_t = 3$ u.m.a. (a) Qual a energia, em MeV, dos prótons produzidos que saem a 45° da direção do feixe? (b) Qual a energia dos trítons correspondentes a esses prótons? (c) Para que direção são ejetados esses trítons?

## Solução

Com $p^2 = 2mE$ (massas em u.m.a., energias em MeV):

**Energia:** $\ E_p + E_t = 3 + 4 = 7$ MeV. **Momento:** $\ \mathbf p_t = \mathbf p_d - \mathbf p_p$:

$$2m_tE_t = 2m_dE_d + 2m_pE_p - 2\sqrt{2m_dE_d}\sqrt{2m_pE_p}\cos45°$$

Com $E_d = 3$: $\ 2\sqrt{12}\,\sqrt{2E_p}\,\tfrac{\sqrt2}{2} = 4\sqrt3\,\sqrt{E_p}$, e

$$6(7 - E_p) = 12 + 2E_p - 4\sqrt3\,\sqrt{E_p}$$

que se reduz a $\ 8E_p - 4\sqrt3\,\sqrt{E_p} - 30 = 0$:

**(a)** $\sqrt{E_p} = 2{,}417 \Rightarrow E_p = 5{,}84$ MeV

**(b)** $E_t = 7 - 5{,}84 = 1{,}16$ MeV

**(c)** $\mathbf p_t = (\sqrt{12} - \sqrt{2E_p}\cos45°;\ -\sqrt{2E_p}\sin45°) = (1{,}05;\ -2{,}42)$: o tríton sai a **66,6°** do outro lado da direção de incidência.

> **Resposta do livro:** (a) 4,85 MeV; (b) 2,15 MeV; −37,8°. Esses valores não satisfazem a conservação do momento com os dados do enunciado (o ângulo −37,8° é o mesmo da resposta do Problema 16); o código desta pasta confere as duas leis de conservação para os valores acima.

## Resultado

![Resultado](resultado.png)

```text
Ep = 5.843 MeV; Et = 1.157 MeV; |pt|² /2mt = 1.157; ângulo = -66.6 graus
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
