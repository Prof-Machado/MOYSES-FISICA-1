%% Problema 1.15 - O metodo de Aristarco
clear; clc;

%% Dados
thetaAristarco = 87;          % graus, angulo medido por Aristarco
razaoReal = 389;              % d_S/d_L real (Sol/Lua)

%% Calculo
razaoAristarco = 1 / cosd(thetaAristarco);
thetaReal = acosd(1 / razaoReal);

%% Resultado
fprintf('(a) dS/dL = %.1f\n', razaoAristarco);
fprintf('(b) theta real = %.2f graus\n', thetaReal);
