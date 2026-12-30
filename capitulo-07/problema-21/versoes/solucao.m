%% Problema 7.21 - A Escada Rolante

%% Dados
g = 9.8; m = 70.0;

%% Item (a) - potência mínima para 100 pessoas subirem em 60 s
Pa = 100*m*g*7.5/60;

%% Itens (b) e (c) - potência do motor com a escada em movimento
vz = 0.60*7.5/12;
P = m*g*vz;
W = P*10;

%% Resultado
fprintf('(a) %.1f W\n', Pa);
fprintf('(b) P = %.2f W, W = %.1f J\n', P, W);
fprintf('(c) %.0f W\n', P);
