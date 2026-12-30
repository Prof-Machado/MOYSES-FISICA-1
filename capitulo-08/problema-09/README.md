# **PROBLEMA 8.9 · A MINA DE TRÊS FRAGMENTOS**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 8, Problema 9.

## Enunciado

No plano horizontal, uma mina inicialmente parada se despedaça em três fragmentos de massa igual, $m = 100$ g cada. Enquanto um deles segue para oeste, os outros dois se afastam fazendo ângulos com a direção leste: $60^\circ$ para o lado norte e $30^\circ$ para o lado sul. Sabendo que a explosão libera, ao todo, $K = 4000$ J de energia cinética, determine o módulo da velocidade inicial de cada um dos três fragmentos.

## Solução

Momento total nulo (massas iguais), com $v_1$ para oeste, $v_2$ a 60° N de E e $v_3$ a 30° S de E:

$$\text{norte:}\ v_2\sin60° = v_3\sin30° \Rightarrow v_3 = \sqrt3\,v_2$$
$$\text{leste:}\ v_1 = v_2\cos60° + v_3\cos30° = 2v_2$$

Energia: $\ \tfrac{1}{2}(0{,}1)(4 + 1 + 3)\,v_2^2 = 4000 \Rightarrow v_2 = 100$ m/s

$$v_1 = 200\ \text{m/s},\quad v_2 = 100\ \text{m/s},\quad v_3 = 173\ \text{m/s}$$

## Resultado

![Resultado](resultado.png)

```text
v1 = 200.0, v2 = 100.0, v3 = 173.2 m/s; momento total = [0. 0.]
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
