%% Problema 10.16 - Atração de um Fio Retilíneo

%% Dados
G = 1.0; m = 1.0; M = 1.0; L = 2.0; D = 3.0;

%% Cálculo: F = integral de D-L a D de G*m*M/L/x^2 dx
F = integral(@(x) G * m * M / L ./ x.^2, D - L, D);

%% Resultado
fprintf('F numérica = %.6f; GmM/D(D-L) = %.6f\n', F, G*m*M/(D*(D-L)));
