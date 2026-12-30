# **PROBLEMA 12.5 · CONE EM TORNO DO EIXO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 12, Problema 5.

## Enunciado

Deduza o momento de inércia em torno do próprio eixo de simetria de um cone circular reto, maciço e homogêneo (massa $M$, raio da base $R$). Dica: fatie o sólido em discos finíssimos de espessura infinitesimal, cujos raios diminuem do círculo da base até o vértice.

## Solução

Altura $h$; à distância $z$ do vértice o disco tem raio $\rho = Rz/h$ e massa $dm = \rho_v\pi\rho^2dz$, com $\rho_v = 3M/\pi R^2h$.

$$I = \int\tfrac{1}{2}\rho^2\,dm = \frac{\rho_v\pi}{2}\frac{R^4}{h^4}\int_0^h z^4\,dz = \frac{\rho_v\pi R^4h}{10} = \frac{3}{10}MR^2$$

## Resultado

![Resultado](resultado.png)

```text
I/(M R²) = 0.30000; 3/10 = 0.3
```

## Dossiê completo (LaTeX)

Derivação completa, em formato acadêmico: [SOLUÇÃO/solucao.tex](SOLUÇÃO/solucao.tex) · [SOLUÇÃO/solucao.pdf](SOLUÇÃO/solucao.pdf)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
