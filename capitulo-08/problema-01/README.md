# **PROBLEMA 8.1 · SEPARAÇÃO DOS VEÍCULOS ESPACIAIS**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 8, Problema 1.

## Enunciado

Dois veículos espaciais, de massas $m_1 = 1000$ kg e $m_2 = 2000$ kg, viajam acoplados numa órbita. Uma pequena carga explosiva, detonada entre eles, separa o conjunto ao longo da reta que une os dois centros de massa, liberando ao sistema uma energia cinética total de $K = 3000$ J, medida no referencial do centro de massa comum. Determine com que velocidade relativa os dois veículos se afastam um do outro após a explosão.

## Solução

No referencial do CM o momento total é nulo: $m_1v_1 = m_2v_2$. A energia cinética nesse referencial escreve-se com a massa reduzida $\mu$ e a velocidade relativa:

$$\mu = \frac{m_1m_2}{m_1+m_2} = \frac{2000}{3}\ \text{kg},\qquad \tfrac{1}{2}\mu v_{rel}^2 = 3000\ \text{J}$$

$$v_{rel} = \sqrt{\frac{2\times3000}{2000/3}} = 3\ \text{m/s}$$

(1000 kg a 2 m/s e 2000 kg a 1 m/s, em sentidos opostos.)

## Resultado

![Resultado](resultado.png)

```text
mu = 666.7 kg; v_rel = 3.000 m/s; v1 = 2.00, v2 = 1.00 m/s
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
