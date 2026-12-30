%% Problema 2.14 - Profundidade do Poco

%% Dados
g = 9.8;       % m/s^2
c = 330.0;     % m/s, velocidade do som
T = 2.0;       % s, tempo total (queda + som)

%% Queda + propagacao do som: g/(2c) tq^2 + tq - T = 0
A = g / (2 * c);
tq = (-1 + sqrt(1 + 4 * A * T)) / (2 * A);
h = g * tq^2 / 2;
t_som = h / c;

%% Resultado
fprintf('t queda = %.3f s, t som = %.3f s\n', tq, t_som);
fprintf('h = %.1f m\n', h);
