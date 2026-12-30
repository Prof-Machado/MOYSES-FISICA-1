# **PROBLEMA 8.14 · O 3º ESTÁGIO DO SATURNO V**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 8, Problema 14.

## Enunciado

No conjunto Apolo/Saturno V, considerando apenas seu terceiro estágio, com dados típicos de projeto, são queimados $105\,000$ kg de combustível em $475$ s, com empuxo de $90\,000$ kgf; a massa total desse estágio (sem a carga) é $115\,000$ kg, e a cápsula Apolo tem massa $23\,000$ kg. Determine, desprezando forças externas: (a) a rapidez com que os gases de combustão deixam o foguete, relativa a ele; (b) o incremento de velocidade ganho pelo conjunto ao longo da queima desse estágio. Compare esse incremento com o valor tabelado para o lançamento real e atribua a diferença à gravidade e à resistência atmosférica residuais atuantes durante a subida.

## Solução

**Dados do 3º estágio:** combustível 105 000 kg queimado em 475 s; empuxo 90 000 kgf; massa total do estágio 115 000 kg; Apolo 23 000 kg.

**(a)** $\left\lvert\dfrac{dm}{dt}\right\rvert = \dfrac{105\,000}{475} = 221$ kg/s; empuxo $= 90\,000\times9{,}8 = 8{,}82\times10^{5}$ N

$$v_e = \frac{8{,}82\times10^{5}}{221} = 3{,}99\times10^{3}\ \text{m/s} \approx 4\ \text{km/s}$$

**(b)** Massa inicial $M_0 = 115\,000 + 23\,000 = 138\,000$ kg; final $M_f = 33\,000$ kg.

$$\Delta v = v_e\ln\frac{M_0}{M_f} = 3990\times\ln\frac{138}{33} = 5{,}71\ \text{km/s} \approx 2{,}06\times10^{4}\ \text{km/h}$$

A tabela indica de 24 000 a 40 000 km/h ($1{,}6\times10^{4}$ km/h); a diferença vem da gravidade e do arrasto residual.

## Resultado

![Resultado](resultado.png)

```text
dm/dt = 221.1 kg/s; (a) ve = 3990 m/s; (b) dv = 5709 m/s = 20551 km/h
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
