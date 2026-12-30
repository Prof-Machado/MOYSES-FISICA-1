%% Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 8.17 · A Serpente Encantada

%% Dados
m = 1.0;
l = 2.0;
h = 0.6;
g = 9.8;

%% Cálculo
y = linspace(0, h, 100001);
W_numerico = trapz(y, (m / l) * g * y);
W_formula = m * g * h^2 / (2 * l);

%% Resultado
fprintf('integral = %.5f J; fórmula = %.5f J\n', W_numerico, W_formula);
