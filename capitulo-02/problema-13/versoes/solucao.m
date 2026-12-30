%% Problema 2.13 - A Bola De Volei E A Rede

%% Dados
g = 9.8;
t1 = 0.3;   % instante em que passa pela rede subindo
t2 = 1.7;   % instante em que passa pela rede descendo

%% (a) Velocidade de lancamento
v0 = g * (t1 + t2) / 2;

%% (b) Altura maxima
hmax = v0^2 / (2 * g);

%% (c) Altura da rede
zrede = g * t1 * t2 / 2;

%% Resultado
fprintf('(a) v0 = %.1f m/s\n', v0);
fprintf('(b) h max = %.2f m\n', hmax);
fprintf('(c) rede = %.2f m\n', zrede);
