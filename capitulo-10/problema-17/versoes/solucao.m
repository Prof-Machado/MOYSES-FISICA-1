%% Problema 10.17 - Atração de um Anel

%% Dados
G = 1.0; m = 1.0; M = 1.0; a = 1.0;
Dt = 1.3;               % distância de teste ao plano do anel
N = 20000;               % número de elementos do anel

%% Cálculo: soma dos elementos do anel vs. fórmula fechada
dF = G * m * (M / N) * Dt / (a^2 + Dt^2)^1.5;
soma = dF * N;
formula = G * m * M * Dt / (a^2 + Dt^2)^1.5;

D = linspace(0, 5, 400);
F = G * m * M * D / (a^2 + D.^2).^1.5;
[~, idx] = max(F);

%% Resultado
fprintf('D = 1,3a: soma dos elementos = %.6f; fórmula = %.6f\n', soma, formula);
fprintf('máximo em D = a/sqrt2 = %.3f\n', D(idx));
