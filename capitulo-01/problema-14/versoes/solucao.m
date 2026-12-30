%% Problema 1.14 - Idade de uma rocha
clear; clc;

%% Dados
T = 4.5e9;        % anos, meia-vida do U-238
massaU = 1.58; molarU = 238;   % g, g/mol
massaPb = 0.342; molarPb = 206; % g, g/mol

%% Calculo
NU = massaU / molarU;
NPb = massaPb / molarPb;
t = T * log(1 + NPb/NU) / log(2);

%% Resultado
fprintf('N_Pb/N_U = %.4f\n', NPb/NU);
fprintf('t = %.3e anos\n', t);
