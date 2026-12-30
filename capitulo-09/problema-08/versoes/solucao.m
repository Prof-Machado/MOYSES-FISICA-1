%% Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 9.8 · A Bala Que Atravessa O Pêndulo

%% Dados
m = 0.005; M = 2.0; vi = 400.0; vf = 100.0; g = 9.8;

%% Cálculo
V = m * (vi - vf) / M;
h = V^2 / (2 * g);
t_travessia = 0.03 / ((vi + vf) / 2);

%% Resultado
fprintf('V = %.3f m/s; h = %.2f cm; travessia de 3 cm ~ %.1e s\n', V, 100 * h, t_travessia);
fprintf('V = m(vi - vf)/M = 0,75 m/s\n');
fprintf('h = V^2/2g = 2,9 cm\n');
