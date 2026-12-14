# **PROBLEMA 10.3 · ENERGIA NA ÓRBITA CIRCULAR**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 10, Problema 3. Enunciado em paráfrase fiel.

## Enunciado

Para uma partícula em órbita circular em torno de um centro de força gravitacional, demonstre que: (a) a energia total é a metade da energia potencial associada à órbita; (b) a velocidade é inversamente proporcional à raiz quadrada do raio.

## Solução

Órbita circular: $\ \dfrac{mv^2}{r} = \dfrac{GMm}{r^2} \Rightarrow mv^2 = \dfrac{GMm}{r}$.

**(a)** $$E = \tfrac{1}{2}mv^2 - \frac{GMm}{r} = \frac{GMm}{2r} - \frac{GMm}{r} = -\frac{GMm}{2r} = \frac{U}{2}$$

**(b)** $$v = \sqrt{\frac{GM}{r}} \propto r^{-1/2}$$

## Resultado

![Resultado](resultado.png)

```text
r = 7.0e+06: E/U = 0.500; v*sqrt(r) = 2.000e+07
r = 2.8e+07: E/U = 0.500; v*sqrt(r) = 2.000e+07
```

## Como rodar

```bash
python solucao.py
```
