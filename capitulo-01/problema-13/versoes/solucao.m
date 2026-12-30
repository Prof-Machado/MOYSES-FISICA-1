%% Problema 1.13 - Uranio-238 desde a origem do universo
clear; clc;

%% Dados
T = 4.5e9;   % anos, meia-vida do U-238
t = 10e9;    % anos, idade do universo

%% Calculo
resta = 2^(-t/T);

%% Resultado
fprintf('resta %.3f, desintegrou %.3f\n', resta, 1 - resta);
