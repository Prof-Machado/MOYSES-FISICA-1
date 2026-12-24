# **PROBLEMA 8.1 · SEPARAÇÃO DOS VEÍCULOS ESPACIAIS**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 8, Problema 1.

## Enunciado

Dois veículos espaciais em órbita estão acoplados; um tem massa de 1000 kg e o outro de 2000 kg. Para separá-los, detona-se entre eles uma pequena carga explosiva, que comunica ao conjunto uma energia cinética total de 3000 J em relação ao centro de massa. A separação ocorre ao longo da linha que une os centros de massa dos dois veículos. Com que velocidade relativa eles se separam?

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

## Como rodar

```bash
python solucao.py
```
