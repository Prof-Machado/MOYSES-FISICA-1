# **MOYSÉS · FÍSICA BÁSICA 1 · SOLUÇÕES**

<p align="center">
  <img src="https://readme-typing-svg.herokuapp.com?size=30&duration=3000&color=0A66C2&center=true&vCenter=true&width=900&lines=F%C3%8DSICA+B%C3%81SICA+1+%C2%B7+MEC%C3%82NICA;Problemas+resolvidos+passo+a+passo;Python+%7C+gr%C3%A1fico+%7C+tabela+%7C+equa%C3%A7%C3%A3o"/>
</p>
<p align="center">
<img src="https://img.shields.io/badge/Moys%C3%A9s%20Nussenzveig-4%C2%AA%20ed.-004080?style=for-the-badge" />
<img src="https://img.shields.io/badge/F%C3%ADsica%20B%C3%A1sica-Mec%C3%A2nica-0A66C2?style=for-the-badge" />
<img src="https://img.shields.io/badge/Python-Matplotlib-3776AB?style=for-the-badge&logo=python&logoColor=white" />
<img src="https://img.shields.io/badge/MATLAB-versão%20alternativa-E16737?style=for-the-badge&logo=mathworks&logoColor=white" />
<img src="https://img.shields.io/badge/Wolfram%20Language-versão%20alternativa-DD1100?style=for-the-badge&logo=wolframmathematica&logoColor=white" />
<img src="https://img.shields.io/badge/Licen%C3%A7a-MIT-green?style=for-the-badge" />
</p>
<p align="center">
<a href="https://github.com/Prof-Machado/MOYSES-FISICA-1/actions/workflows/compile-latex.yml"><img src="https://github.com/Prof-Machado/MOYSES-FISICA-1/actions/workflows/compile-latex.yml/badge.svg" /></a>
<img src="https://img.shields.io/badge/Problemas-241-0A66C2?style=flat-square" />
<img src="https://img.shields.io/badge/Capítulos-13-0A66C2?style=flat-square" />
<img src="https://img.shields.io/badge/Linguagens%20por%20problema-3-0A66C2?style=flat-square" />
</p>

Soluções dos problemas propostos no **Curso de Física Básica 1 — Mecânica** (H. Moysés Nussenzveig, 4ª ed., Blucher), organizadas por capítulo. Cada problema tem enunciado, solução, código em Python e o resultado em gráfico, tabela ou equação — e, dentro de `versoes/`, a mesma solução adaptada para MATLAB e Wolfram Language.

Os enunciados estão resumidos; o texto original está no livro.

Autora: Manuela Yasmin Menezes Machado · [LinkedIn](https://www.linkedin.com/in/profmachado/)

## Estrutura

```
MOYSES-FISICA-1/
├── README.md                 ← Este sumário
├── LICENSE                   ← MIT
└── capitulo-NN/              ← Um capítulo por pasta
    ├── README.md             ← Índice do capítulo: tema, resposta e imagem de cada problema
    └── problema-NN/          ← Um problema por pasta
        ├── README.md         ← Enunciado, hipóteses, solução passo a passo e resultado
        ├── solucao.py        ← Código em Python que faz as contas e gera a imagem
        ├── resultado.png     ← Gráfico, tabela ou equação final
        ├── SOLUÇÃO/          ← Dossiê da solução em LaTeX
        │   ├── solucao.tex
        │   └── solucao.pdf
        └── versoes/          ← A mesma solução em outras linguagens
            ├── solucao.m     ← Versão em MATLAB
            └── solucao.wl    ← Versão em Wolfram Language (Mathematica)
```

## Versões em MATLAB e Wolfram Language

Todos os 241 problemas têm, em `versoes/`, a mesma solução adaptada — não traduzida literalmente — para a sintaxe e as convenções de cada ambiente: `solucao.m` usa só funções nativas do MATLAB, seções em `%% Nome`; `solucao.wl` usa só funções nativas do Wolfram Language, seções em `(* Nome *)`. As duas reproduzem o resultado numérico do `solucao.py` da mesma pasta, sem a parte de geração de gráfico/imagem (essa fica só na versão Python, que já gera `resultado.png`).

## Como rodar

```bash
pip install matplotlib numpy
cd capitulo-01/problema-07
python solucao.py
```

## Sumário
<!-- SUMARIO -->
### [CAPÍTULO 1 · INTRODUÇÃO](capitulo-01/)

| | | | |
|:-:|:-:|:-:|:-:|
| <a href="capitulo-01/problema-01/"><img src="capitulo-01/problema-01/resultado.png" width="200"><br><b>1.1</b> Fios de cabelo</a> | <a href="capitulo-01/problema-02/"><img src="capitulo-01/problema-02/resultado.png" width="200"><br><b>1.2</b> Folhas de uma árvore</a> | <a href="capitulo-01/problema-03/"><img src="capitulo-01/problema-03/resultado.png" width="200"><br><b>1.3</b> Dívida externa em notas de r$ 1,00</a> | <a href="capitulo-01/problema-04/"><img src="capitulo-01/problema-04/resultado.png" width="200"><br><b>1.4</b> Gotas de chuva em 1 km²</a> |
| <a href="capitulo-01/problema-05/"><img src="capitulo-01/problema-05/resultado.png" width="200"><br><b>1.5</b> Grãos de areia e átomos num grão</a> | <a href="capitulo-01/problema-06/"><img src="capitulo-01/problema-06/resultado.png" width="200"><br><b>1.6</b> Oxigênio no elevador preso</a> | <a href="capitulo-01/problema-07/"><img src="capitulo-01/problema-07/resultado.png" width="200"><br><b>1.7</b> Luz do sol até a terra e plutão</a> | <a href="capitulo-01/problema-08/"><img src="capitulo-01/problema-08/resultado.png" width="200"><br><b>1.8</b> Matéria no universo</a> |
| <a href="capitulo-01/problema-09/"><img src="capitulo-01/problema-09/resultado.png" width="200"><br><b>1.9</b> População da terra no ano 3000</a> | <a href="capitulo-01/problema-10/"><img src="capitulo-01/problema-10/resultado.png" width="200"><br><b>1.10</b> O último suspiro de júlio césar</a> | <a href="capitulo-01/problema-11/"><img src="capitulo-01/problema-11/resultado.png" width="200"><br><b>1.11</b> Diâmetro angular do sol</a> | <a href="capitulo-01/problema-12/"><img src="capitulo-01/problema-12/resultado.png" width="200"><br><b>1.12</b> O parsec</a> |
| <a href="capitulo-01/problema-13/"><img src="capitulo-01/problema-13/resultado.png" width="200"><br><b>1.13</b> Urânio-238 desde a origem do universo</a> | <a href="capitulo-01/problema-14/"><img src="capitulo-01/problema-14/resultado.png" width="200"><br><b>1.14</b> Idade de uma rocha</a> | <a href="capitulo-01/problema-15/"><img src="capitulo-01/problema-15/resultado.png" width="200"><br><b>1.15</b> O método de aristarco</a> | <a href="capitulo-01/problema-16/"><img src="capitulo-01/problema-16/resultado.png" width="200"><br><b>1.16</b> O contador de areia de arquimedes</a> |

### [CAPÍTULO 2 · MOVIMENTO UNIDIMENSIONAL](capitulo-02/)

| | | | |
|:-:|:-:|:-:|:-:|
| <a href="capitulo-02/problema-01/"><img src="capitulo-02/problema-01/resultado.png" width="200"><br><b>2.1</b> A lebre e a tartaruga</a> | <a href="capitulo-02/problema-02/"><img src="capitulo-02/problema-02/resultado.png" width="200"><br><b>2.2</b> Carro de corrida de 0 a 100 km/h</a> | <a href="capitulo-02/problema-03/"><img src="capitulo-02/problema-03/resultado.png" width="200"><br><b>2.3</b> Velocidade média em três trechos</a> | <a href="capitulo-02/problema-04/"><img src="capitulo-02/problema-04/resultado.png" width="200"><br><b>2.4</b> Decolagem do jato</a> |
| <a href="capitulo-02/problema-05/"><img src="capitulo-02/problema-05/resultado.png" width="200"><br><b>2.5</b> Gráficos do velocímetro</a> | <a href="capitulo-02/problema-06/"><img src="capitulo-02/problema-06/resultado.png" width="200"><br><b>2.6</b> Aceleração crescente a = bt</a> | <a href="capitulo-02/problema-07/"><img src="capitulo-02/problema-07/resultado.png" width="200"><br><b>2.7</b> Distância de parada</a> | <a href="capitulo-02/problema-08/"><img src="capitulo-02/problema-08/resultado.png" width="200"><br><b>2.8</b> O sinal amarelo</a> |
| <a href="capitulo-02/problema-09/"><img src="capitulo-02/problema-09/resultado.png" width="200"><br><b>2.9</b> Ultrapassagem segura</a> | <a href="capitulo-02/problema-10/"><img src="capitulo-02/problema-10/resultado.png" width="200"><br><b>2.10</b> O trem entre duas estações</a> | <a href="capitulo-02/problema-11/"><img src="capitulo-02/problema-11/resultado.png" width="200"><br><b>2.11</b> Malabarismo com duas bolas</a> | <a href="capitulo-02/problema-12/"><img src="capitulo-02/problema-12/resultado.png" width="200"><br><b>2.12</b> Medindo g com dois instantes</a> |
| <a href="capitulo-02/problema-13/"><img src="capitulo-02/problema-13/resultado.png" width="200"><br><b>2.13</b> A bola de vôlei e a rede</a> | <a href="capitulo-02/problema-14/"><img src="capitulo-02/problema-14/resultado.png" width="200"><br><b>2.14</b> Profundidade do poço</a> | <a href="capitulo-02/problema-15/"><img src="capitulo-02/problema-15/resultado.png" width="200"><br><b>2.15</b> O vaso que cai do edifício</a> | <a href="capitulo-02/problema-16/"><img src="capitulo-02/problema-16/resultado.png" width="200"><br><b>2.16</b> O foguete meteorológico</a> |
| <a href="capitulo-02/problema-17/"><img src="capitulo-02/problema-17/resultado.png" width="200"><br><b>2.17</b> Gráfico v × t da fig. 2.19</a> | <a href="capitulo-02/problema-18/"><img src="capitulo-02/problema-18/resultado.png" width="200"><br><b>2.18</b> Derivada da integral</a> |  |  |

### [CAPÍTULO 3 · MOVIMENTO BIDIMENSIONAL](capitulo-03/)

| | | | |
|:-:|:-:|:-:|:-:|
| <a href="capitulo-03/problema-01/"><img src="capitulo-03/problema-01/resultado.png" width="200"><br><b>3.1</b> O caçador e o macaco</a> | <a href="capitulo-03/problema-02/"><img src="capitulo-03/problema-02/resultado.png" width="200"><br><b>3.2</b> Brasília, belém, manaus</a> | <a href="capitulo-03/problema-03/"><img src="capitulo-03/problema-03/resultado.png" width="200"><br><b>3.3</b> Limites da soma de dois vetores</a> | <a href="capitulo-03/problema-04/"><img src="capitulo-03/problema-04/resultado.png" width="200"><br><b>3.4</b> Ângulo entre a+b e a−b</a> |
| <a href="capitulo-03/problema-05/"><img src="capitulo-03/problema-05/resultado.png" width="200"><br><b>3.5</b> São paulo, rio e belo horizonte</a> | <a href="capitulo-03/problema-06/"><img src="capitulo-03/problema-06/resultado.png" width="200"><br><b>3.6</b> O helicóptero</a> | <a href="capitulo-03/problema-07/"><img src="capitulo-03/problema-07/resultado.png" width="200"><br><b>3.7</b> Pedra arrastada pela enxurrada</a> | <a href="capitulo-03/problema-08/"><img src="capitulo-03/problema-08/resultado.png" width="200"><br><b>3.8</b> O jato da mangueira</a> |
| <a href="capitulo-03/problema-09/"><img src="capitulo-03/problema-09/resultado.png" width="200"><br><b>3.9</b> Saque jornada nas estrelas</a> | <a href="capitulo-03/problema-10/"><img src="capitulo-03/problema-10/resultado.png" width="200"><br><b>3.10</b> O arremesso de basquete</a> | <a href="capitulo-03/problema-11/"><img src="capitulo-03/problema-11/resultado.png" width="200"><br><b>3.11</b> O resultado de galileu</a> | <a href="capitulo-03/problema-12/"><img src="capitulo-03/problema-12/resultado.png" width="200"><br><b>3.12</b> A parábola de segurança</a> |
| <a href="capitulo-03/problema-13/"><img src="capitulo-03/problema-13/resultado.png" width="200"><br><b>3.13</b> O pênalti e o apanhador de bola</a> | <a href="capitulo-03/problema-14/"><img src="capitulo-03/problema-14/resultado.png" width="200"><br><b>3.14</b> O passe e a cabeçada</a> | <a href="capitulo-03/problema-15/"><img src="capitulo-03/problema-15/resultado.png" width="200"><br><b>3.15</b> Alcance igual a 4 alturas</a> | <a href="capitulo-03/problema-16/"><img src="capitulo-03/problema-16/resultado.png" width="200"><br><b>3.16</b> O canhão e a montanha</a> |
| <a href="capitulo-03/problema-17/"><img src="capitulo-03/problema-17/resultado.png" width="200"><br><b>3.17</b> Pedra que cai do balão</a> | <a href="capitulo-03/problema-18/"><img src="capitulo-03/problema-18/resultado.png" width="200"><br><b>3.18</b> Os ponteiros do relógio</a> | <a href="capitulo-03/problema-19/"><img src="capitulo-03/problema-19/resultado.png" width="200"><br><b>3.19</b> Velocidade devida à terra</a> | <a href="capitulo-03/problema-20/"><img src="capitulo-03/problema-20/resultado.png" width="200"><br><b>3.20</b> A ultracentrífuga</a> |
| <a href="capitulo-03/problema-21/"><img src="capitulo-03/problema-21/resultado.png" width="200"><br><b>3.21</b> Quando os ponteiros coincidem</a> | <a href="capitulo-03/problema-22/"><img src="capitulo-03/problema-22/resultado.png" width="200"><br><b>3.22</b> Rodas ligadas por correia</a> | <a href="capitulo-03/problema-23/"><img src="capitulo-03/problema-23/resultado.png" width="200"><br><b>3.23</b> Quanto tempo a roda girou</a> | <a href="capitulo-03/problema-24/"><img src="capitulo-03/problema-24/resultado.png" width="200"><br><b>3.24</b> O carro na pista circular</a> |
| <a href="capitulo-03/problema-25/"><img src="capitulo-03/problema-25/resultado.png" width="200"><br><b>3.25</b> A fumaça do trem</a> | <a href="capitulo-03/problema-26/"><img src="capitulo-03/problema-26/resultado.png" width="200"><br><b>3.26</b> O bombardeiro e o carro</a> | <a href="capitulo-03/problema-27/"><img src="capitulo-03/problema-27/resultado.png" width="200"><br><b>3.27</b> Atravessando o rio</a> | <a href="capitulo-03/problema-28/"><img src="capitulo-03/problema-28/resultado.png" width="200"><br><b>3.28</b> Dois navios em ilhéus</a> |
| <a href="capitulo-03/problema-29/"><img src="capitulo-03/problema-29/resultado.png" width="200"><br><b>3.29</b> Dois trens na estação</a> | <a href="capitulo-03/problema-30/"><img src="capitulo-03/problema-30/resultado.png" width="200"><br><b>3.30</b> Ida e volta com vento</a> |  |  |

### [CAPÍTULO 4 · OS PRINCÍPIOS DA DINÂMICA](capitulo-04/)

| | | | |
|:-:|:-:|:-:|:-:|
| <a href="capitulo-04/problema-01/"><img src="capitulo-04/problema-01/resultado.png" width="200"><br><b>4.1</b> Três forças em equilíbrio</a> | <a href="capitulo-04/problema-02/"><img src="capitulo-04/problema-02/resultado.png" width="200"><br><b>4.2</b> O acrobata na corda bamba</a> | <a href="capitulo-04/problema-03/"><img src="capitulo-04/problema-03/resultado.png" width="200"><br><b>4.3</b> Cordas e viga</a> | <a href="capitulo-04/problema-04/"><img src="capitulo-04/problema-04/resultado.png" width="200"><br><b>4.4</b> Nó entre duas polias</a> |
| <a href="capitulo-04/problema-05/"><img src="capitulo-04/problema-05/resultado.png" width="200"><br><b>4.5</b> Três fios no teto</a> | <a href="capitulo-04/problema-06/"><img src="capitulo-04/problema-06/resultado.png" width="200"><br><b>4.6</b> Bala que penetra na árvore</a> | <a href="capitulo-04/problema-07/"><img src="capitulo-04/problema-07/resultado.png" width="200"><br><b>4.7</b> O salto da pulga</a> | <a href="capitulo-04/problema-08/"><img src="capitulo-04/problema-08/resultado.png" width="200"><br><b>4.8</b> O martelo e o prego</a> |
| <a href="capitulo-04/problema-09/"><img src="capitulo-04/problema-09/resultado.png" width="200"><br><b>4.9</b> Carro sem freio na ladeira</a> | <a href="capitulo-04/problema-10/"><img src="capitulo-04/problema-10/resultado.png" width="200"><br><b>4.10</b> Escorregadeira e piscina</a> | <a href="capitulo-04/problema-11/"><img src="capitulo-04/problema-11/resultado.png" width="200"><br><b>4.11</b> Bloco puxado por corda com massa</a> | <a href="capitulo-04/problema-12/"><img src="capitulo-04/problema-12/resultado.png" width="200"><br><b>4.12</b> Disco puxado por um peso</a> |
| <a href="capitulo-04/problema-13/"><img src="capitulo-04/problema-13/resultado.png" width="200"><br><b>4.13</b> Pêndulo no dispositivo giratório</a> |  |  |  |

### [CAPÍTULO 5 · APLICAÇÕES DAS LEIS DE NEWTON](capitulo-05/)

| | | | |
|:-:|:-:|:-:|:-:|
| <a href="capitulo-05/problema-01/"><img src="capitulo-05/problema-01/resultado.png" width="200"><br><b>5.1</b> O pulo na lua</a> | <a href="capitulo-05/problema-02/"><img src="capitulo-05/problema-02/resultado.png" width="200"><br><b>5.2</b> Onde a lua equilibra a terra</a> | <a href="capitulo-05/problema-03/"><img src="capitulo-05/problema-03/resultado.png" width="200"><br><b>5.3</b> Átomo de hidrogênio</a> | <a href="capitulo-05/problema-04/"><img src="capitulo-05/problema-04/resultado.png" width="200"><br><b>5.4</b> Bolinhas de isopor carregadas</a> |
| <a href="capitulo-05/problema-05/"><img src="capitulo-05/problema-05/resultado.png" width="200"><br><b>5.5</b> Subida e descida com resistência do ar</a> | <a href="capitulo-05/problema-06/"><img src="capitulo-05/problema-06/resultado.png" width="200"><br><b>5.6</b> Duas molas e um peso</a> | <a href="capitulo-05/problema-07/"><img src="capitulo-05/problema-07/resultado.png" width="200"><br><b>5.7</b> Bloco na rampa com atrito</a> | <a href="capitulo-05/problema-08/"><img src="capitulo-05/problema-08/resultado.png" width="200"><br><b>5.8</b> Associação de molas</a> |
| <a href="capitulo-05/problema-09/"><img src="capitulo-05/problema-09/resultado.png" width="200"><br><b>5.9</b> Máquina de atwood</a> | <a href="capitulo-05/problema-10/"><img src="capitulo-05/problema-10/resultado.png" width="200"><br><b>5.10</b> Três massas e três polias</a> | <a href="capitulo-05/problema-11/"><img src="capitulo-05/problema-11/resultado.png" width="200"><br><b>5.11</b> O pintor na plataforma</a> | <a href="capitulo-05/problema-12/"><img src="capitulo-05/problema-12/resultado.png" width="200"><br><b>5.12</b> Blocos em dois planos inclinados</a> |
| <a href="capitulo-05/problema-13/"><img src="capitulo-05/problema-13/resultado.png" width="200"><br><b>5.13</b> Bloco na prancha inclinada</a> | <a href="capitulo-05/problema-14/"><img src="capitulo-05/problema-14/resultado.png" width="200"><br><b>5.14</b> Bloquinho sobre a prancha</a> | <a href="capitulo-05/problema-15/"><img src="capitulo-05/problema-15/resultado.png" width="200"><br><b>5.15</b> Equilíbrio no plano de 45°</a> | <a href="capitulo-05/problema-16/"><img src="capitulo-05/problema-16/resultado.png" width="200"><br><b>5.16</b> A centrífuga do parque</a> |
| <a href="capitulo-05/problema-17/"><img src="capitulo-05/problema-17/resultado.png" width="200"><br><b>5.17</b> Curva sem derrapar</a> | <a href="capitulo-05/problema-18/"><img src="capitulo-05/problema-18/resultado.png" width="200"><br><b>5.18</b> Sobrelevação do trilho</a> | <a href="capitulo-05/problema-19/"><img src="capitulo-05/problema-19/resultado.png" width="200"><br><b>5.19</b> Bolinha presa a dois fios</a> | <a href="capitulo-05/problema-20/"><img src="capitulo-05/problema-20/resultado.png" width="200"><br><b>5.20</b> Elétrons entre placas defletoras</a> |
| <a href="capitulo-05/problema-21/"><img src="capitulo-05/problema-21/resultado.png" width="200"><br><b>5.21</b> Elétron no campo da terra</a> | <a href="capitulo-05/problema-22/"><img src="capitulo-05/problema-22/resultado.png" width="200"><br><b>5.22</b> Prótons no campo magnético</a> |  |  |

### [CAPÍTULO 6 · TRABALHO E ENERGIA MECÂNICA](capitulo-06/)

| | | | |
|:-:|:-:|:-:|:-:|
| <a href="capitulo-06/problema-01/"><img src="capitulo-06/problema-01/resultado.png" width="200"><br><b>6.1</b> Martelo e prego pela energia</a> | <a href="capitulo-06/problema-02/"><img src="capitulo-06/problema-02/resultado.png" width="200"><br><b>6.2</b> O suporte retirado</a> | <a href="capitulo-06/problema-03/"><img src="capitulo-06/problema-03/resultado.png" width="200"><br><b>6.3</b> Partícula no trilho</a> | <a href="capitulo-06/problema-04/"><img src="capitulo-06/problema-04/resultado.png" width="200"><br><b>6.4</b> Polia móvel e polia fixa</a> |
| <a href="capitulo-06/problema-05/"><img src="capitulo-06/problema-05/resultado.png" width="200"><br><b>6.5</b> O estilingue</a> | <a href="capitulo-06/problema-06/"><img src="capitulo-06/problema-06/resultado.png" width="200"><br><b>6.6</b> O pão na balança</a> | <a href="capitulo-06/problema-07/"><img src="capitulo-06/problema-07/resultado.png" width="200"><br><b>6.7</b> Força dada por um gráfico</a> | <a href="capitulo-06/problema-08/"><img src="capitulo-06/problema-08/resultado.png" width="200"><br><b>6.8</b> Potencial cúbico</a> |
| <a href="capitulo-06/problema-09/"><img src="capitulo-06/problema-09/resultado.png" width="200"><br><b>6.9</b> Duas lâminas e uma mola</a> | <a href="capitulo-06/problema-10/"><img src="capitulo-06/problema-10/resultado.png" width="200"><br><b>6.10</b> O cabo que escorrega da polia</a> | <a href="capitulo-06/problema-11/"><img src="capitulo-06/problema-11/resultado.png" width="200"><br><b>6.11</b> O poço de potencial</a> | <a href="capitulo-06/problema-12/"><img src="capitulo-06/problema-12/resultado.png" width="200"><br><b>6.12</b> Carrinho freado na areia</a> |
| <a href="capitulo-06/problema-13/"><img src="capitulo-06/problema-13/resultado.png" width="200"><br><b>6.13</b> Bloco contra a mola</a> | <a href="capitulo-06/problema-14/"><img src="capitulo-06/problema-14/resultado.png" width="200"><br><b>6.14</b> O pêndulo a meia velocidade</a> |  |  |

### [CAPÍTULO 7 · CONSERVAÇÃO DA ENERGIA NO MOVIMENTO GERAL](capitulo-07/)

| | | | |
|:-:|:-:|:-:|:-:|
| <a href="capitulo-07/problema-01/"><img src="capitulo-07/problema-01/resultado.png" width="200"><br><b>7.1</b> Trabalho para arrastar o bloco</a> | <a href="capitulo-07/problema-02/"><img src="capitulo-07/problema-02/resultado.png" width="200"><br><b>7.2</b> Trabalho da força magnética</a> | <a href="capitulo-07/problema-03/"><img src="capitulo-07/problema-03/resultado.png" width="200"><br><b>7.3</b> Soma e diferença de mesmo módulo</a> | <a href="capitulo-07/problema-04/"><img src="capitulo-07/problema-04/resultado.png" width="200"><br><b>7.4</b> Diagonais do cubo</a> |
| <a href="capitulo-07/problema-05/"><img src="capitulo-07/problema-05/resultado.png" width="200"><br><b>7.5</b> Conta no aro</a> | <a href="capitulo-07/problema-06/"><img src="capitulo-07/problema-06/resultado.png" width="200"><br><b>7.6</b> Corpo no aro preso a uma mola</a> | <a href="capitulo-07/problema-07/"><img src="capitulo-07/problema-07/resultado.png" width="200"><br><b>7.7</b> Trabalho num quadrado</a> | <a href="capitulo-07/problema-08/"><img src="capitulo-07/problema-08/resultado.png" width="200"><br><b>7.8</b> Potencial no semiespaço</a> |
| <a href="capitulo-07/problema-09/"><img src="capitulo-07/problema-09/resultado.png" width="200"><br><b>7.9</b> Oscilador isotrópico</a> | <a href="capitulo-07/problema-10/"><img src="capitulo-07/problema-10/resultado.png" width="200"><br><b>7.10</b> Bolinhas no triângulo</a> | <a href="capitulo-07/problema-11/"><img src="capitulo-07/problema-11/resultado.png" width="200"><br><b>7.11</b> Escapar da terra</a> | <a href="capitulo-07/problema-12/"><img src="capitulo-07/problema-12/resultado.png" width="200"><br><b>7.12</b> Escape da lua</a> |
| <a href="capitulo-07/problema-13/"><img src="capitulo-07/problema-13/resultado.png" width="200"><br><b>7.13</b> O satélite síncrono</a> | <a href="capitulo-07/problema-14/"><img src="capitulo-07/problema-14/resultado.png" width="200"><br><b>7.14</b> Trabalhos virtuais</a> | <a href="capitulo-07/problema-15/"><img src="capitulo-07/problema-15/resultado.png" width="200"><br><b>7.15</b> O vagão no plano inclinado</a> | <a href="capitulo-07/problema-16/"><img src="capitulo-07/problema-16/resultado.png" width="200"><br><b>7.16</b> Carro em potência máxima</a> |
| <a href="capitulo-07/problema-17/"><img src="capitulo-07/problema-17/resultado.png" width="200"><br><b>7.17</b> Bloco, rampa e mola</a> | <a href="capitulo-07/problema-18/"><img src="capitulo-07/problema-18/resultado.png" width="200"><br><b>7.18</b> Bolinha no círculo vertical</a> | <a href="capitulo-07/problema-19/"><img src="capitulo-07/problema-19/resultado.png" width="200"><br><b>7.19</b> O esquimó e o iglu</a> | <a href="capitulo-07/problema-20/"><img src="capitulo-07/problema-20/resultado.png" width="200"><br><b>7.20</b> O looping</a> |
| <a href="capitulo-07/problema-21/"><img src="capitulo-07/problema-21/resultado.png" width="200"><br><b>7.21</b> A escada rolante</a> |  |  |  |

### [CAPÍTULO 8 · CONSERVAÇÃO DO MOMENTO](capitulo-08/)

| | | | |
|:-:|:-:|:-:|:-:|
| <a href="capitulo-08/problema-01/"><img src="capitulo-08/problema-01/resultado.png" width="200"><br><b>8.1</b> Separação dos veículos espaciais</a> | <a href="capitulo-08/problema-02/"><img src="capitulo-08/problema-02/resultado.png" width="200"><br><b>8.2</b> O recuo do rifle</a> | <a href="capitulo-08/problema-03/"><img src="capitulo-08/problema-03/resultado.png" width="200"><br><b>8.3</b> O recuo do canhão</a> | <a href="capitulo-08/problema-04/"><img src="capitulo-08/problema-04/resultado.png" width="200"><br><b>8.4</b> A troca da bola entre patinadores</a> |
| <a href="capitulo-08/problema-05/"><img src="capitulo-08/problema-05/resultado.png" width="200"><br><b>8.5</b> O remador e a estaca</a> | <a href="capitulo-08/problema-06/"><img src="capitulo-08/problema-06/resultado.png" width="200"><br><b>8.6</b> O salto do mocinho</a> | <a href="capitulo-08/problema-07/"><img src="capitulo-08/problema-07/resultado.png" width="200"><br><b>8.7</b> O gafanhoto na folha</a> | <a href="capitulo-08/problema-08/"><img src="capitulo-08/problema-08/resultado.png" width="200"><br><b>8.8</b> O rojão que explode</a> |
| <a href="capitulo-08/problema-09/"><img src="capitulo-08/problema-09/resultado.png" width="200"><br><b>8.9</b> A mina de três fragmentos</a> | <a href="capitulo-08/problema-10/"><img src="capitulo-08/problema-10/resultado.png" width="200"><br><b>8.10</b> Cm da barra dobrada</a> | <a href="capitulo-08/problema-11/"><img src="capitulo-08/problema-11/resultado.png" width="200"><br><b>8.11</b> Cm da placa oabcd</a> | <a href="capitulo-08/problema-12/"><img src="capitulo-08/problema-12/resultado.png" width="200"><br><b>8.12</b> Cm do disco furado</a> |
| <a href="capitulo-08/problema-13/"><img src="capitulo-08/problema-13/resultado.png" width="200"><br><b>8.13</b> O lançamento do saturno v</a> | <a href="capitulo-08/problema-14/"><img src="capitulo-08/problema-14/resultado.png" width="200"><br><b>8.14</b> O 3º estágio do saturno v</a> | <a href="capitulo-08/problema-15/"><img src="capitulo-08/problema-15/resultado.png" width="200"><br><b>8.15</b> O empuxo do avião a jato</a> | <a href="capitulo-08/problema-16/"><img src="capitulo-08/problema-16/resultado.png" width="200"><br><b>8.16</b> Erguendo a corrente</a> |
| <a href="capitulo-08/problema-17/"><img src="capitulo-08/problema-17/resultado.png" width="200"><br><b>8.17</b> A serpente encantada</a> | <a href="capitulo-08/problema-18/"><img src="capitulo-08/problema-18/resultado.png" width="200"><br><b>8.18</b> A gota que cresce</a> | <a href="capitulo-08/problema-19/"><img src="capitulo-08/problema-19/resultado.png" width="200"><br><b>8.19</b> O caminhão-tanque</a> | <a href="capitulo-08/problema-20/"><img src="capitulo-08/problema-20/resultado.png" width="200"><br><b>8.20</b> A inércia da energia</a> |

### [CAPÍTULO 9 · COLISÕES](capitulo-09/)

| | | | |
|:-:|:-:|:-:|:-:|
| <a href="capitulo-09/problema-01/"><img src="capitulo-09/problema-01/resultado.png" width="200"><br><b>9.1</b> Forças impulsivas</a> | <a href="capitulo-09/problema-02/"><img src="capitulo-09/problema-02/resultado.png" width="200"><br><b>9.2</b> O modelo corpuscular da luz</a> | <a href="capitulo-09/problema-03/"><img src="capitulo-09/problema-03/resultado.png" width="200"><br><b>9.3</b> Colisão elástica vista do cm</a> | <a href="capitulo-09/problema-04/"><img src="capitulo-09/problema-04/resultado.png" width="200"><br><b>9.4</b> Massa reduzida e energia interna</a> |
| <a href="capitulo-09/problema-05/"><img src="capitulo-09/problema-05/resultado.png" width="200"><br><b>9.5</b> Uma bola contra duas</a> | <a href="capitulo-09/problema-06/"><img src="capitulo-09/problema-06/resultado.png" width="200"><br><b>9.6</b> Transferência de energia</a> | <a href="capitulo-09/problema-07/"><img src="capitulo-09/problema-07/resultado.png" width="200"><br><b>9.7</b> O pêndulo de newton</a> | <a href="capitulo-09/problema-08/"><img src="capitulo-09/problema-08/resultado.png" width="200"><br><b>9.8</b> A bala que atravessa o pêndulo</a> |
| <a href="capitulo-09/problema-09/"><img src="capitulo-09/problema-09/resultado.png" width="200"><br><b>9.9</b> A perícia do acidente</a> | <a href="capitulo-09/problema-10/"><img src="capitulo-09/problema-10/resultado.png" width="200"><br><b>9.10</b> O creme de leite na balança</a> | <a href="capitulo-09/problema-11/"><img src="capitulo-09/problema-11/resultado.png" width="200"><br><b>9.11</b> Caminhão contra carro no cruzamento</a> | <a href="capitulo-09/problema-12/"><img src="capitulo-09/problema-12/resultado.png" width="200"><br><b>9.12</b> Deflexão de 60° no cm</a> |
| <a href="capitulo-09/problema-13/"><img src="capitulo-09/problema-13/resultado.png" width="200"><br><b>9.13</b> Átomo contra molécula de hidrogênio</a> | <a href="capitulo-09/problema-14/"><img src="capitulo-09/problema-14/resultado.png" width="200"><br><b>9.14</b> Deflexão de 90° no laboratório</a> | <a href="capitulo-09/problema-15/"><img src="capitulo-09/problema-15/resultado.png" width="200"><br><b>9.15</b> A descoberta do nêutron</a> | <a href="capitulo-09/problema-16/"><img src="capitulo-09/problema-16/resultado.png" width="200"><br><b>9.16</b> Alfa espalhada por nêutron</a> |
| <a href="capitulo-09/problema-17/"><img src="capitulo-09/problema-17/resultado.png" width="200"><br><b>9.17</b> A reação d + d → p + t</a> | <a href="capitulo-09/problema-18/"><img src="capitulo-09/problema-18/resultado.png" width="200"><br><b>9.18</b> Identificando o núcleo alvo</a> | <a href="capitulo-09/problema-19/"><img src="capitulo-09/problema-19/resultado.png" width="200"><br><b>9.19</b> Discos no colchão de ar</a> | <a href="capitulo-09/problema-20/"><img src="capitulo-09/problema-20/resultado.png" width="200"><br><b>9.20</b> O modelo de newton para a resistência</a> |

### [CAPÍTULO 10 · GRAVITAÇÃO](capitulo-10/)

| | | | |
|:-:|:-:|:-:|:-:|
| <a href="capitulo-10/problema-01/"><img src="capitulo-10/problema-01/resultado.png" width="200"><br><b>10.1</b> A massa da lua pela apolo 8</a> | <a href="capitulo-10/problema-02/"><img src="capitulo-10/problema-02/resultado.png" width="200"><br><b>10.2</b> Órbita rasante e densidade</a> | <a href="capitulo-10/problema-03/"><img src="capitulo-10/problema-03/resultado.png" width="200"><br><b>10.3</b> Energia na órbita circular</a> | <a href="capitulo-10/problema-04/"><img src="capitulo-10/problema-04/resultado.png" width="200"><br><b>10.4</b> Escape a partir da órbita rasante</a> |
| <a href="capitulo-10/problema-05/"><img src="capitulo-10/problema-05/resultado.png" width="200"><br><b>10.5</b> A densidade do sol</a> | <a href="capitulo-10/problema-06/"><img src="capitulo-10/problema-06/resultado.png" width="200"><br><b>10.6</b> A massa da galáxia</a> | <a href="capitulo-10/problema-07/"><img src="capitulo-10/problema-07/resultado.png" width="200"><br><b>10.7</b> O buraco negro de laplace</a> | <a href="capitulo-10/problema-08/"><img src="capitulo-10/problema-08/resultado.png" width="200"><br><b>10.8</b> Três massas num triângulo</a> |
| <a href="capitulo-10/problema-09/"><img src="capitulo-10/problema-09/resultado.png" width="200"><br><b>10.9</b> A estrela dupla sirius</a> | <a href="capitulo-10/problema-10/"><img src="capitulo-10/problema-10/resultado.png" width="200"><br><b>10.10</b> Duas massas que se atraem</a> | <a href="capitulo-10/problema-11/"><img src="capitulo-10/problema-11/resultado.png" width="200"><br><b>10.11</b> Duas esferas de chumbo</a> | <a href="capitulo-10/problema-12/"><img src="capitulo-10/problema-12/resultado.png" width="200"><br><b>10.12</b> O túnel pelo centro da terra</a> |
| <a href="capitulo-10/problema-13/"><img src="capitulo-10/problema-13/resultado.png" width="200"><br><b>10.13</b> Campo dentro de uma camada esférica</a> | <a href="capitulo-10/problema-14/"><img src="capitulo-10/problema-14/resultado.png" width="200"><br><b>10.14</b> Esfera com cavidade</a> | <a href="capitulo-10/problema-15/"><img src="capitulo-10/problema-15/resultado.png" width="200"><br><b>10.15</b> Energia própria de uma esfera</a> | <a href="capitulo-10/problema-16/"><img src="capitulo-10/problema-16/resultado.png" width="200"><br><b>10.16</b> Atração de um fio retilíneo</a> |
| <a href="capitulo-10/problema-17/"><img src="capitulo-10/problema-17/resultado.png" width="200"><br><b>10.17</b> Atração de um anel</a> |  |  |  |

### [CAPÍTULO 11 · ROTAÇÕES E MOMENTO ANGULAR](capitulo-11/)

| | | | |
|:-:|:-:|:-:|:-:|
| <a href="capitulo-11/problema-01/"><img src="capitulo-11/problema-01/resultado.png" width="200"><br><b>11.1</b> Área orientada</a> | <a href="capitulo-11/problema-02/"><img src="capitulo-11/problema-02/resultado.png" width="200"><br><b>11.2</b> Dipolo num campo uniforme</a> | <a href="capitulo-11/problema-03/"><img src="capitulo-11/problema-03/resultado.png" width="200"><br><b>11.3</b> Momento angular de duas partículas</a> | <a href="capitulo-11/problema-04/"><img src="capitulo-11/problema-04/resultado.png" width="200"><br><b>11.4</b> Os patinadores que dão as mãos</a> |
| <a href="capitulo-11/problema-05/"><img src="capitulo-11/problema-05/resultado.png" width="200"><br><b>11.5</b> O átomo de bohr</a> | <a href="capitulo-11/problema-06/"><img src="capitulo-11/problema-06/resultado.png" width="200"><br><b>11.6</b> O potencial efetivo</a> | <a href="capitulo-11/problema-07/"><img src="capitulo-11/problema-07/resultado.png" width="200"><br><b>11.7</b> Órbitas pelo potencial efetivo</a> | <a href="capitulo-11/problema-08/"><img src="capitulo-11/problema-08/resultado.png" width="200"><br><b>11.8</b> A 3ª lei de kepler e mercúrio</a> |
| <a href="capitulo-11/problema-09/"><img src="capitulo-11/problema-09/resultado.png" width="200"><br><b>11.9</b> Espalhamento de rutherford</a> | <a href="capitulo-11/problema-10/"><img src="capitulo-11/problema-10/resultado.png" width="200"><br><b>11.10</b> Força repulsiva em 1/r³</a> | <a href="capitulo-11/problema-11/"><img src="capitulo-11/problema-11/resultado.png" width="200"><br><b>11.11</b> O momento angular da roda</a> | <a href="capitulo-11/problema-12/"><img src="capitulo-11/problema-12/resultado.png" width="200"><br><b>11.12</b> O pêndulo cônico puxado pelo orifício</a> |
| <a href="capitulo-11/problema-13/"><img src="capitulo-11/problema-13/resultado.png" width="200"><br><b>11.13</b> Duas massas numa mola</a> | <a href="capitulo-11/problema-14/"><img src="capitulo-11/problema-14/resultado.png" width="200"><br><b>11.14</b> O regulador centrífugo</a> | <a href="capitulo-11/problema-15/"><img src="capitulo-11/problema-15/resultado.png" width="200"><br><b>11.15</b> Impulso numa armação quadrada</a> | <a href="capitulo-11/problema-16/"><img src="capitulo-11/problema-16/resultado.png" width="200"><br><b>11.16</b> O disco que gruda no haltere</a> |

### [CAPÍTULO 12 · DINÂMICA DE CORPOS RÍGIDOS](capitulo-12/)

| | | | |
|:-:|:-:|:-:|:-:|
| <a href="capitulo-12/problema-01/"><img src="capitulo-12/problema-01/resultado.png" width="200"><br><b>12.1</b> Teorema dos eixos perpendiculares</a> | <a href="capitulo-12/problema-02/"><img src="capitulo-12/problema-02/resultado.png" width="200"><br><b>12.2</b> Placa retangular e disco</a> | <a href="capitulo-12/problema-03/"><img src="capitulo-12/problema-03/resultado.png" width="200"><br><b>12.3</b> Anel circular (lâmina)</a> | <a href="capitulo-12/problema-04/"><img src="capitulo-12/problema-04/resultado.png" width="200"><br><b>12.4</b> Cubo em torno de um diâmetro</a> |
| <a href="capitulo-12/problema-05/"><img src="capitulo-12/problema-05/resultado.png" width="200"><br><b>12.5</b> Cone em torno do eixo</a> | <a href="capitulo-12/problema-06/"><img src="capitulo-12/problema-06/resultado.png" width="200"><br><b>12.6</b> A porta empurrada</a> | <a href="capitulo-12/problema-07/"><img src="capitulo-12/problema-07/resultado.png" width="200"><br><b>12.7</b> A bala no tampo giratório</a> | <a href="capitulo-12/problema-08/"><img src="capitulo-12/problema-08/resultado.png" width="200"><br><b>12.8</b> O alçapão que cai</a> |
| <a href="capitulo-12/problema-09/"><img src="capitulo-12/problema-09/resultado.png" width="200"><br><b>12.9</b> A polia com massa</a> | <a href="capitulo-12/problema-10/"><img src="capitulo-12/problema-10/resultado.png" width="200"><br><b>12.10</b> Plano inclinado com polia</a> | <a href="capitulo-12/problema-11/"><img src="capitulo-12/problema-11/resultado.png" width="200"><br><b>12.11</b> A fita métrica</a> | <a href="capitulo-12/problema-12/"><img src="capitulo-12/problema-12/resultado.png" width="200"><br><b>12.12</b> Disco no plano puxado por fita</a> |
| <a href="capitulo-12/problema-13/"><img src="capitulo-12/problema-13/resultado.png" width="200"><br><b>12.13</b> A haste que cai</a> | <a href="capitulo-12/problema-14/"><img src="capitulo-12/problema-14/resultado.png" width="200"><br><b>12.14</b> A roda que sobe a rampa</a> | <a href="capitulo-12/problema-15/"><img src="capitulo-12/problema-15/resultado.png" width="200"><br><b>12.15</b> Bola rolando sobre o domo</a> | <a href="capitulo-12/problema-16/"><img src="capitulo-12/problema-16/resultado.png" width="200"><br><b>12.16</b> O ioiô puxado</a> |
| <a href="capitulo-12/problema-17/"><img src="capitulo-12/problema-17/resultado.png" width="200"><br><b>12.17</b> A bola de boliche</a> | <a href="capitulo-12/problema-18/"><img src="capitulo-12/problema-18/resultado.png" width="200"><br><b>12.18</b> A precessão do giroscópio</a> | <a href="capitulo-12/problema-19/"><img src="capitulo-12/problema-19/resultado.png" width="200"><br><b>12.19</b> O pião cônico</a> | <a href="capitulo-12/problema-20/"><img src="capitulo-12/problema-20/resultado.png" width="200"><br><b>12.20</b> O tambor e o degrau</a> |
| <a href="capitulo-12/problema-21/"><img src="capitulo-12/problema-21/resultado.png" width="200"><br><b>12.21</b> A escada na parede lisa</a> | <a href="capitulo-12/problema-22/"><img src="capitulo-12/problema-22/resultado.png" width="200"><br><b>12.22</b> Até onde sobe o homem na escada</a> | <a href="capitulo-12/problema-23/"><img src="capitulo-12/problema-23/resultado.png" width="200"><br><b>12.23</b> A pilha de blocos</a> |  |

### [CAPÍTULO 13 · FORÇAS DE INÉRCIA](capitulo-13/)

| | | | |
|:-:|:-:|:-:|:-:|
| <a href="capitulo-13/problema-01/"><img src="capitulo-13/problema-01/resultado.png" width="200"><br><b>13.1</b> O caçador e o macaco, visto pelo macaco</a> | <a href="capitulo-13/problema-02/"><img src="capitulo-13/problema-02/resultado.png" width="200"><br><b>13.2</b> Bloco e mola no carrinho acelerado</a> | <a href="capitulo-13/problema-03/"><img src="capitulo-13/problema-03/resultado.png" width="200"><br><b>13.3</b> A bola no caminhão</a> | <a href="capitulo-13/problema-04/"><img src="capitulo-13/problema-04/resultado.png" width="200"><br><b>13.4</b> Balança no elevador</a> |
| <a href="capitulo-13/problema-05/"><img src="capitulo-13/problema-05/resultado.png" width="200"><br><b>13.5</b> O caixote na carroceria</a> | <a href="capitulo-13/problema-06/"><img src="capitulo-13/problema-06/resultado.png" width="200"><br><b>13.6</b> O bloco na cunha acelerada</a> | <a href="capitulo-13/problema-07/"><img src="capitulo-13/problema-07/resultado.png" width="200"><br><b>13.7</b> A superfície da água no balde girante</a> | <a href="capitulo-13/problema-08/"><img src="capitulo-13/problema-08/resultado.png" width="200"><br><b>13.8</b> O desvio do fio de prumo</a> |
| <a href="capitulo-13/problema-09/"><img src="capitulo-13/problema-09/resultado.png" width="200"><br><b>13.9</b> Coriolis numa massa de ar</a> | <a href="capitulo-13/problema-10/"><img src="capitulo-13/problema-10/resultado.png" width="200"><br><b>13.10</b> Deflexão gravitacional da luz</a> | <a href="capitulo-13/problema-11/"><img src="capitulo-13/problema-11/resultado.png" width="200"><br><b>13.11</b> Princípio de mach: estimativa de γ</a> |  |

<!-- REPOS -->
---

## Repositórios

| Área | Repositório | Descrição |
|---|---|---|
| Site e portfólio | [LINKSTREE](https://github.com/Prof-Machado/linkstree) | Site pessoal com os projetos OEFCI, ISS e KUBRIK |
| Física básica | **MOYSES-FISICA-1** (este) | Soluções do Curso de Física Básica 1 (Mecânica) |
| Física e matemática | [MATH-PHYSICS-CODE-PLOTS](https://github.com/Prof-Machado/MATH-PHYSICS-CODE-PLOTS) | Problemas resolvidos com código e gráfico |
| Física e matemática | [MATH-PHYSICS-JS-ANIMATIONS](https://github.com/Prof-Machado/MATH-PHYSICS-JS-ANIMATIONS) | Animações em HTML, CSS e JavaScript |
| Física e engenharia química | [PHYSICS-CHEMENG-SIMULATIONS-TABLES](https://github.com/Prof-Machado/PHYSICS-CHEMENG-SIMULATIONS-TABLES) | Simulações com animação e tabela de resultados |
| Física computacional | [OCTAVE_CODES-PHYSICS](https://github.com/Prof-Machado/OCTAVE_CODES-PHYSICS) | Métodos numéricos em Octave |
| Física computacional | [MATHEMATICA_CODES_FUNCTIONS](https://github.com/Prof-Machado/MATHEMATICA_CODES_FUNCTIONS) | Funções em Wolfram Mathematica |
| HackaTruck MakerSpace | [Desafios-HackaTruck-MakerSpace](https://github.com/Prof-Machado/Desafios-HackaTruck-MakerSpace) | Aulas e desafios em Swift |
| HackaTruck MakerSpace | [Hacka.Nutri](https://github.com/Prof-Machado/Hacka.Nutri) | Aplicativo de saúde em Swift |
