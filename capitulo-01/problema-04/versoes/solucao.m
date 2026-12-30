%% Problema 1.4 - Gotas de chuva em 1 km^2
clear; clc;

%% Dados
V = 1e6 * 1e-2;  % m^3 de agua (1 km^2 x 1 cm de chuva)
d = 2e-3;        % m, diametro de uma gota

%% Calculo
v = pi * d^3 / 6;   % m^3, volume de uma gota
N = V / v;

%% Resultado
fprintf('V = %.0e m^3, gota v = %.1e m^3\n', V, v);
fprintf('N = %.1e gotas (ordem de grandeza 10^12)\n', N);
