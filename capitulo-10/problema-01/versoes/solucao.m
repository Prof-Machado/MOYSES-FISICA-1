%% Problema 10.1 - A Massa da Lua pela Apolo 8

%% Dados
G = 6.67e-11;       % constante gravitacional, N m^2/kg^2
r = 1.851e6;        % raio da órbita, m
T = 119 * 60;       % período, s

%% Cálculo
M = 4 * pi^2 * r^3 / (G * T^2);

%% Resultado
fprintf('M = %.3e kg\n', M);
