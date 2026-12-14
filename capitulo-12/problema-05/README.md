# **PROBLEMA 12.5 · CONE EM TORNO DO EIXO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 12, Problema 5. Enunciado em paráfrase fiel.

## Enunciado

Calcule o momento de inércia de um cone circular reto homogêneo, de massa $M$ e raio da base $R$, em relação ao seu eixo. Sugestão: considere o cone uma pilha de discos de espessura infinitesimal e raios decrescentes.

## Solução

Altura $h$; à distância $z$ do vértice o disco tem raio $\rho = Rz/h$ e massa $dm = \rho_v\pi\rho^2dz$, com $\rho_v = 3M/\pi R^2h$.

$$I = \int\tfrac{1}{2}\rho^2\,dm = \frac{\rho_v\pi}{2}\frac{R^4}{h^4}\int_0^h z^4\,dz = \frac{\rho_v\pi R^4h}{10} = \frac{3}{10}MR^2$$

## Resultado

![Resultado](resultado.png)

```text
I/(M R²) = 0.30000; 3/10 = 0.3
```

## Como rodar

```bash
python solucao.py
```
