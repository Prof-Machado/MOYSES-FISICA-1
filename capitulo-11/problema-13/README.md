# **PROBLEMA 11.13 · DUAS MASSAS NUMA MOLA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 11, Problema 13. Enunciado em paráfrase fiel.

## Enunciado

Duas partículas de massa $m$ estão presas às extremidades de uma mola de massa desprezível e comprimento relaxado $l_0$. A mola é esticada até o dobro desse comprimento e solta depois de se comunicar às partículas velocidades iguais e opostas ($v_0$, $-v_0$), perpendiculares à mola, com $kl_0^2 = 6mv_0^2$. Calcule as componentes radial e transversal ($v_r$, $v_\theta$) da velocidade das partículas quando a mola volta a passar pelo comprimento relaxado.

## Solução

CM parado no meio da mola. Momento angular (cada partícula a $l_0$ do CM no início e a $l_0/2$ no fim):

$$2mv_0l_0 = 2mv_\theta\frac{l_0}{2} \Rightarrow v_\theta = 2v_0$$

Energia (a mola começa esticada de $l_0$):

$$2\cdot\tfrac{1}{2}mv_0^2 + \tfrac{1}{2}kl_0^2 = 2\cdot\tfrac{1}{2}m(v_r^2 + v_\theta^2)$$

$$mv_0^2 + 3mv_0^2 = m(v_r^2 + 4v_0^2) \Rightarrow v_r = 0$$

## Resultado

![Resultado](resultado.png)

```text
v_theta = 2.0; v_r² = 0.000000
```

## Como rodar

```bash
python solucao.py
```
