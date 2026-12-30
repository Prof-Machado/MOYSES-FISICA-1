%% Problema 6.12 - Carrinho Freado na Areia

%% Dados
g = 9.8;
h = 5.0;
t = 1.25;

%% Calculo
vA = sqrt(2 * g * h);
mu = vA / (g * t);

%% Resultado
fprintf('vA = %.3f m/s\n', vA);
fprintf('mu = %.3f\n', mu);
