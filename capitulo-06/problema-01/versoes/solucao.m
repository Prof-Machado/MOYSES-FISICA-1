%% Problema 6.1 - Martelo e Prego pela Energia

%% Dados
M = 0.5;
g = 9.8;
v = 5.0;
l = 0.01;

%% Calculo
h = v^2 / (2 * g);
F = 0.5 * M * v^2 / l;

%% Resultado
fprintf('h = %.3f m\n', h);
fprintf('F/(Mg) = %.1f = h/l = %.1f\n', F / (M * g), h / l);
