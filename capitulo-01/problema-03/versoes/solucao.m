%% Problema 1.3 - Divida externa em notas de R$ 1,00
clear; clc;

%% Dados
divida_usd = 230e9;  % dolares
cambio = 3.0;        % R$/US$
c = 0.14; l = 0.065; e = 1e-4;  % m, dimensoes de uma nota

%% Calculo
N = divida_usd * cambio;   % numero de notas
V = N * c * l * e;          % m^3
h = N * e;                  % m, altura se empilhadas

%% Resultado
fprintf('N = %.1e notas\n', N);
fprintf('V = %.1e m^3 (cubo de %.0f m de lado)\n', V, V^(1/3));
fprintf('h = %.1e m = %.0e km\n', h, h/1e3);
