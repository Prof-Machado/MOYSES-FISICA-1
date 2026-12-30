# **PROBLEMA 9.6 · TRANSFERÊNCIA DE ENERGIA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 9, Problema 6.

## Enunciado

(a) Uma partícula de massa $m$ e velocidade $v$ atinge de frente, elasticamente, outra partícula de massa $m'$ parada. Escreva, em função de $\lambda = m'/m$, qual fração $f$ da energia cinética passa de uma para a outra. Para qual $\lambda$ essa fração é máxima, e qual o valor correspondente? (b) Suponha agora que uma terceira partícula, de massa $m''$, parada e alinhada com as outras duas, seja posicionada entre elas. Mostre que a energia repassada de $m$ a $m'$ atinge seu máximo quando $m'' = \sqrt{mm'}$, e que, sempre que $m \neq m'$, essa partícula extra deixa passar mais energia do que no item (a), sem ela.

## Solução

**(a)** $u = \dfrac{2m}{m + m'}v$:

$$f = \frac{m'u^2}{mv^2} = \frac{4\lambda}{(1 + \lambda)^2}$$

$df/d\lambda = 0$ em $\lambda = 1$: $f_{max} = 1$ (massas iguais, transferência total).

**(b)** Duas transferências em série, $f = f(m''/m)\,f(m'/m'')$:

$$f = \frac{16\,m\,m''^2\,m'}{(m + m'')^2\,(m'' + m')^2}$$

Derivando em $m''$: $\ m''^2 = mm' \Rightarrow m'' = \sqrt{mm'}$, com

$$f_{max} = \frac{16\lambda}{(1 + \sqrt\lambda)^4}$$

Comparando com (a): $\dfrac{16\lambda}{(1+\sqrt\lambda)^4} \ge \dfrac{4\lambda}{(1+\lambda)^2} \iff 2(1 + \lambda) \ge (1 + \sqrt\lambda)^2 \iff (1 - \sqrt\lambda)^2 \ge 0$, com igualdade só em $\lambda = 1$.

## Resultado

![Resultado](resultado.png)

```text
lambda = 9: f direto = 0.360; f com m'' ótimo = 0.562; m'' ótimo numérico = 3.006 (sqrt 9 = 3)
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
