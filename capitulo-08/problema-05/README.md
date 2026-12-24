# **PROBLEMA 8.5 · O REMADOR E A ESTACA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 8, Problema 5.

## Enunciado

Um remador de 75 kg, sentado na popa de uma canoa de 150 kg e 3 m de comprimento, deixou-a parada, perpendicular à margem de um lago, com a proa encostada num barranco onde quer amarrá-la a uma estaca. Ele se levanta e caminha até a proa, o que afasta a canoa da margem. Chegando à proa, consegue alcançar com o braço até 80 cm à frente da proa. Conseguirá agarrar a estaca? Se não, quanto falta? Tome o CM da canoa no seu ponto médio e despreze a resistência da água.

## Solução

Sem força horizontal externa, o CM do sistema não se move. O remador anda $L = 3$ m em relação à canoa; a canoa recua $d$:

$$m(L - d) = Md \Rightarrow d = \frac{mL}{m+M} = \frac{75\times3}{225} = 1\ \text{m}$$

A proa fica a 1 m da margem; o braço alcança 0,8 m: **não consegue**, faltam **20 cm**.

## Resultado

![Resultado](resultado.png)

```text
recuo da canoa = 1.00 m; falta = 20 cm
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```
