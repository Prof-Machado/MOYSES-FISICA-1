%% Moysés Nussenzveig, Física Básica 1 (4ª ed.) — Problema 8.7
%% O Gafanhoto na Folha

%% Dados
v = 4.0;
g = 9.8;
L = 0.30;

%% Cálculo (limite angular em que o alcance relativo ultrapassa a folha)
lim = asind(L * g / (1.25 * v^2)) / 2;

%% Resultado
fprintf('theta < %.2f graus ou theta > %.2f graus\n', lim, 90 - lim);
