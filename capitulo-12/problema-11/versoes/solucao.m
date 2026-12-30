%% Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 12.11
%% A Fita Métrica

%% Dados
m = 0.3; g = 9.8; s = 0.8;

%% Barra girando em torno de uma extremidade (I = (1/3) m L^2)
a = 2 * g / 3;
T = m * g / 3;
v2 = 2 * a * s;

%% Conferência energética: (3/4) m v^2 = m g s
E_cinetica = 0.75 * m * v2;
E_potencial = m * g * s;

%% Resultado
fprintf('(a) a = %.3f\n', a);
fprintf('(b) T = %.3f N\n', T);
fprintf('(c) v^2 = %.4f; (3/4) m v^2 = %.4f = m g s = %.4f\n', v2, E_cinetica, E_potencial);
