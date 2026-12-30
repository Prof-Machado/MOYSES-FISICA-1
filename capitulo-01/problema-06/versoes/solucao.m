%% Problema 1.6 - Oxigenio no elevador preso
clear; clc;

%% Dados
cabine = [2, 2, 2.5];   % m, dimensoes da cabine
fracaoO2 = 0.21;
n_pessoas = 10;

%% Calculo
V = prod(cabine) * 1000;   % L de ar
O2 = fracaoO2 * V;
q = 0.5 * 15 * fracaoO2 * 0.15;   % L de O2 absorvido por minuto, por pessoa
t = 0.10 * O2 / (n_pessoas * q);

%% Resultado
fprintf('O2 na cabine = %.0f L, 10%% = %.0f L\n', O2, 0.1*O2);
fprintf('consumo por pessoa = %.3f L/min\n', q);
fprintf('t = %.0f min = %.1f h\n', t, t/60);
