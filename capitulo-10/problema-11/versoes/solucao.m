%% Problema 10.11 - Duas Esferas de Chumbo

%% Dados
G = 6.67e-11;
rho = 11300.0;      % densidade do chumbo, kg/m^3
R = 0.5;            % raio de cada esfera, m

%% Cálculo
m = rho * 4/3 * pi * R^3;
F = G * m^2 / (2 * R)^2;

%% Resultado
fprintf('m = %.1f kg; F = %.3e N = %.3e kgf\n', m, F, F/9.8);
