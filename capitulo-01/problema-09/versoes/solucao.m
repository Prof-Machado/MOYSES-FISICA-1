%% Problema 1.9 - Populacao da Terra no ano 3000
clear; clc;

%% Dados
anoAtual = 2000; anoFuturo = 3000; periodoDuplicacao = 50;  % anos
P0 = 5e9;
Rt = 6.37e6;  % m, raio da Terra

%% Calculo
n = floor((anoFuturo - anoAtual) / periodoDuplicacao);
P = P0 * 2^n;
A = 4 * pi * Rt^2;

%% Resultado
fprintf('duplicacoes = %d\n', n);
fprintf('P = %.1e pessoas (ordem 10^16)\n', P);
fprintf('area por pessoa = %.2f m^2\n', A / P);
