%% Problema 2.11 - Malabarismo Com Duas Bolas

%% Dados
g = 9.8;   % m/s^2
h = 2.0;   % m

%% Velocidade de lancamento e tempo de voo
v0 = sqrt(2 * g * h);
T = 2 * v0 / g;

%% Resultado
fprintf('v0 = %.2f m/s, voo = %.2f s, intervalo = %.2f s\n', v0, T, T / 2);
