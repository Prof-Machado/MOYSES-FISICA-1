# **PROBLEMA 1.16 · O CONTADOR DE AREIA DE ARQUIMEDES**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 1, Problema 16.

## Enunciado

Em seu tratado "O Contador de Areia", Arquimedes inventou uma notação para números muito grandes e estimou quantos grãos de areia caberiam no "Universo" da época, cujo raio era a distância da Terra ao Sol. O número que encontrou, em notação moderna, seria inferior a 10⁵¹. Verifique a estimativa de Arquimedes.

## Solução

Volume do "Universo" ($R = 1\ \text{UA} = 1{,}5\times10^{11}$ m):

$$V = \tfrac43\pi R^3 = 1{,}4\times10^{34}\ \text{m}^3$$

Grão de areia cúbico de lado $d$ (volume $d^3$): $N = V/d^3$.

| Grão $d$ | $N = V/d^3$ |
|---|---|
| 1 mm | $1{,}4\times10^{43}$ |
| 0,1 mm | $1{,}4\times10^{46}$ |
| 0,01 mm (pó finíssimo) | $1{,}4\times10^{49}$ |

Mesmo com grãos de 10 µm, $N < 10^{51}$: a cota de Arquimedes está correta.

## Resultado

![Resultado](resultado.png)

```text
d = 1 mm: N = 1.4e+43
d = 0.1 mm: N = 1.4e+46
d = 0.01 mm: N = 1.4e+49
V = 1.4e+34 m³  ->  N < 10^51 em todos os casos
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```
