%% Problema 1.10 - O ultimo suspiro de Julio Cesar
clear; clc;

%% Dados
NA = 6.02e23;     % 1/mol, Avogadro
Vmolar = 22.4;    % L/mol, volume molar nas CNTP
Vsuspiro = 0.5;   % L, volume de um suspiro
Matm = 5.1e21;    % g, massa da atmosfera
Mmolar = 29;      % g/mol, massa molar do ar

%% Calculo
n = Vsuspiro / Vmolar * NA;   % moleculas por suspiro
N = Matm / Mmolar * NA;        % moleculas na atmosfera
k = n^2 / N;

%% Resultado
fprintf('n = %.1e moleculas por suspiro\n', n);
fprintf('N = %.1e moleculas na atmosfera\n', N);
fprintf('<k> = %.1f  ->  P(pelo menos 1) = %.2f\n', k, 1 - exp(-k));
