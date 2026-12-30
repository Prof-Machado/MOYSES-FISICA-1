%% Moysés Nussenzveig, Física Básica 1 (4ª ed.) — Problema 8.1
%% Separação dos Veículos Espaciais

%% Dados
m1 = 1000.0;
m2 = 2000.0;
K  = 3000.0;

%% Cálculo
mu = m1 * m2 / (m1 + m2);
v  = sqrt(2 * K / mu);
v1 = m2 * v / (m1 + m2);
v2 = m1 * v / (m1 + m2);

%% Resultado
fprintf('mu = %.1f kg; v_rel = %.3f m/s; v1 = %.2f m/s; v2 = %.2f m/s\n', mu, v, v1, v2);
