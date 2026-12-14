# **PROBLEMA 13.10 · DEFLEXÃO GRAVITACIONAL DA LUZ**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 13, Problema 10. Enunciado em paráfrase fiel.

## Enunciado

Com o raciocínio da Seç. 13.7(b) (princípio de equivalência), estime o ângulo de deflexão gravitacional $\theta$ de um raio de luz que, no vácuo, tangencia um corpo esfericamente simétrico de raio $R$ e massa $M$ e percorre depois um trajeto de comprimento $l \ll R$ (de modo que se possa desprezar a variação da gravidade ao longo de $l$). Estime $\theta$ para o Sol ($R = 6{,}95\times10^8$ m, $M = 1{,}99\times10^{30}$ kg) e $l = 10^4$ km.

## Solução

Num elevador em queda livre a luz anda em linha reta; visto de fora, ela "cai" com aceleração $g = GM/R^2$ durante o tempo $t = l/c$. Desvio transversal: $\tfrac{1}{2}gt^2$.

$$\tan\theta = \frac{\frac{1}{2}g\,t^2}{l} = \frac{gl}{2c^2} = \frac{GMl}{2(cR)^2}$$

Para o Sol ($g = 275$ m/s²) e $l = 10^7$ m:

$$\theta = 1{,}5\times10^{-8}\ \text{rad} = 3\times10^{-3}\ \text{segundos de arco}$$

> **Resposta do livro:** o livro escreve $\tfrac{1}{2}mGl/(cR)^2$; o $m$ é a massa $M$ do corpo (a deflexão não depende da massa do fóton).

## Resultado

![Resultado](resultado.png)

```text
g = 275.0 m/s²; theta = 1.53e-08 rad = 3.2e-03 segundos de arco
```

## Como rodar

```bash
python solucao.py
```
