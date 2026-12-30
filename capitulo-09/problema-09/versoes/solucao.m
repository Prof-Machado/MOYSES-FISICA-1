%% Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 9.9 · A Perícia Do Acidente

%% Dados
mu_c = 0.6; g = 9.8; d = 10.5;

%% Cálculo
V = sqrt(2 * mu_c * g * d);
v = 3600 * V / 2400;

%% Resultado
fprintf('V = %.2f m/s; v = %.2f m/s = %.1f km/h\n', V, v, 3.6 * v);
fprintf('V = sqrt(2 mu_c g d) = 11,1 m/s\n');
fprintf('v = (3600/2400) V = 16,7 m/s = 60 km/h\n');
