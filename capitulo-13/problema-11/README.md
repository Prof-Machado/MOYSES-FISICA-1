# **PROBLEMA 13.11 · PRINCÍPIO DE MACH: ESTIMATIVA DE γ**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 13, Problema 11.

## Enunciado

Em eletromagnetismo, uma carga $q_1$ submetida a aceleração $a$ produz sobre uma carga $q_2$ em repouso, a uma distância $r$, uma força elétrica de intensidade $kq_1q_2a/(c^2r)$. Postule, por analogia, que uma massa $M$ acelerada com aceleração $a$ gera sobre uma massa $m$ parada, à mesma distância $r$, uma força gravitacional de intensidade $GMma/(c^2r)$. Suponha agora que, no referencial de $m$, cada uma das demais massas do universo esteja sujeita a essa mesma aceleração $a$; somando escalarmente (em vez de vetorialmente) o módulo de cada contribuição, a força total sobre $m$ equivaleria a $\gamma ma$, com $\gamma = \sum_i GM_i/(c^2r_i)$ estendida a todo o cosmos. O Princípio de Mach exigiria $\gamma \sim 1$. Para estimar esse valor, distribua a massa $M_U$ do Universo de maneira uniforme numa esfera de raio $R_U$, com $m$ posicionada exatamente no centro. Mostre que, nessas condições, $\gamma = \dfrac{3}{2}\dfrac{GM_U}{c^2R_U}$, e calcule numericamente $\gamma$ usando o valor de $M_U$ obtido no Cap. 1, Probl. 8, e $R_U \sim 2\times10^{10}$ anos-luz.

## Solução

Com densidade $\rho_U = 3M_U/4\pi R_U^3$, a casca de raio $r$ contribui com $dM = \rho_U4\pi r^2dr$:

$$\gamma = \frac{G}{c^2}\int_0^{R_U}\frac{\rho_U4\pi r^2}{r}\,dr = \frac{2\pi G\rho_UR_U^2}{c^2} = \frac{3}{2}\frac{GM_U}{c^2R_U}$$

Com $M_U \sim 10^{52}$ kg (Cap. 1, Probl. 8) e $R_U = 2\times10^{10}$ anos-luz $= 1{,}9\times10^{26}$ m:

$$\gamma \sim \frac{1{,}5\times6{,}67\times10^{-11}\times10^{52}}{9\times10^{16}\times1{,}9\times10^{26}} \sim 6\times10^{-2}$$

Não muito longe de 1, considerada a incerteza das estimativas cosmológicas.

## Resultado

![Resultado](resultado.png)

```text
integral: 1.5000 (3/2); R_U = 1.89e+26 m; gamma = 0.059
```

## Dossiê completo (LaTeX)

[SOLUÇÃO/solucao.pdf](SOLUÇÃO/solucao.pdf) · [SOLUÇÃO/solucao.tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
