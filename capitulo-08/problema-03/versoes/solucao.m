%% Moysés Nussenzveig, Física Básica 1 (4ª ed.) — Problema 8.3
%% O Recuo do Canhão

%% Dados
m  = 50.0;
v  = 300.0;
M  = 5000.0;
mu = 0.7;
g  = 9.8;

%% Cálculo
V = m * v * cosd(30) / M;
d = V^2 / (2 * mu * g);

%% Resultado
fprintf('(a) V = %.3f m/s\n', V);
fprintf('(b) d = %.3f m\n', d);
