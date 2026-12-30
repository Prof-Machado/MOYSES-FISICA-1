%% Problema 1.11 - Diametro angular do Sol
clear; clc;

%% Dados
minutosPorDia = 24 * 60;
tEclipse = 2;   % min, duracao do eclipse

%% Calculo
alfa = 360 / minutosPorDia * tEclipse;   % graus
alfaRad = deg2rad(alfa);

%% Resultado
fprintf('alfa = %.2f graus = %.2e rad\n', alfa, alfaRad);
