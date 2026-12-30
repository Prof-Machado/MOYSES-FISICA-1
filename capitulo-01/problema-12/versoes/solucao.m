%% Problema 1.12 - O parsec
clear; clc;

%% Dados
UA = 1.496e11;   % m, unidade astronomica
c = 3.00e8;      % m/s, velocidade da luz
diasPorAno = 365.25;

%% Calculo
theta = deg2rad(1/3600);        % rad, 1 segundo de arco
pc = UA / theta;                 % m
anoLuz = c * diasPorAno * 86400; % m

%% Resultado
fprintf('1 pc = %.3e m = %.2f anos-luz\n', pc, pc / anoLuz);
