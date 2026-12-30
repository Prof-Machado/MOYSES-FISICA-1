%% Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 8.13 · O Lançamento do Saturno V

%% Dados
F = 3.4e7;
dm = 2.1e6 / 150;
M = 2.8e6;
g = 9.8;

%% Cálculo
ve = F / dm;
a = F / M - g;

%% Resultado
fprintf('dm/dt = %.0f kg/s\n', dm);
fprintf('(a) ve = %.0f m/s = %.2f km/s\n', ve, ve/1000);
fprintf('(b) a = %.3f m/s^2\n', a);
