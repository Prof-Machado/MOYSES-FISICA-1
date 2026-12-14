# **PROBLEMA 12.2 · PLACA RETANGULAR E DISCO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 12, Problema 2. Enunciado em paráfrase fiel.

## Enunciado

Usando o teorema dos eixos perpendiculares (Probl. 1), calcule: (a) o momento de inércia de uma placa retangular homogênea de massa $M$ e lados $a$ e $b$ em relação a um eixo perpendicular ao plano, pelo centro da placa; (b) o momento de inércia de um disco de massa $M$ e raio $R$ em torno de um diâmetro.

## Solução

**(a)** Em relação aos eixos do plano pelo centro, a placa é como uma barra: $I_x = \tfrac{1}{12}Mb^2$, $I_y = \tfrac{1}{12}Ma^2$.

$$I_z = \tfrac{1}{12}M(a^2 + b^2)$$

**(b)** Por simetria $I_x = I_y$, e $I_z = \tfrac{1}{2}MR^2$:

$$I_{diâm} = \tfrac{1}{2}I_z = \tfrac{1}{4}MR^2$$

> **Resposta do livro:** em (a) o livro imprime $\tfrac{1}{2}M(a^2 + b^2)$, provavelmente $\tfrac{1}{12}$ com o "1" do 12 perdido na impressão (para um quadrado de lado $a$ isso daria $Ma^2$, mais do que o momento de inércia de toda a massa no canto).

## Resultado

![Resultado](resultado.png)

```text
(a) placa: I/M = 0.4174; (a²+b²)/12 = 0.4167
(b) disco: I_diam/M = 0.2500; R²/4 = 0.2500
```

## Como rodar

```bash
python solucao.py
```
