%% Problema 1.16 - O contador de areia de Arquimedes
clear; clc;

%% Dados
raioUniverso = 1.5e11;   % m, raio do universo de Aristarco (Sol-estrelas)
diametrosGrao = [1, 0.1, 0.01];   % mm
limite = 1e51;                     % maior numero no sistema de Arquimedes

%% Calculo
V = 4/3 * pi * raioUniverso^3;
for d_mm = diametrosGrao
    N = V / (d_mm * 1e-3)^3;
    if N < limite
        cabe = 'sim';
    else
        cabe = 'nao';
    end
    fprintf('d = %.2g mm: N = %.1e  (N < 10^51? %s)\n', d_mm, N, cabe);
end
fprintf('V = %.1e m^3\n', V);
