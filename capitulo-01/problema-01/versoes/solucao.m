%% Problema 1.1 - Fios de cabelo
clear; clc;

%% Dados
raio = 10;          % cm, raio da cabeça
densidade = 200;    % fios por cm^2

%% Calculo
area = 0.5 * 4 * pi * raio^2;   % cm^2, metade de uma esfera
N = densidade * area;

%% Resultado
fprintf('Area do couro cabeludo: %.0f cm^2\n', area);
fprintf('N = %.1e fios (ordem de grandeza 10^5)\n', N);
