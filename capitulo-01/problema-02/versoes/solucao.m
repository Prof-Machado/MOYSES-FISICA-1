%% Problema 1.2 - Folhas de uma arvore
clear; clc;

%% Dados
R = 3.0;        % m, raio da copa
camadas = 5;    % numero de camadas de folhas
folha = 50e-4;  % m^2, area de uma folha

%% Calculo
superficie = 4 * pi * R^2;
N = camadas * superficie / folha;

%% Resultado
fprintf('Superficie da copa: %.0f m^2\n', superficie);
fprintf('N = %.1e folhas (ordem de grandeza 10^5)\n', N);
