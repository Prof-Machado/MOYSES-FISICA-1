%% Moysés Nussenzveig, Física Básica 1 (4ª ed.) — Problema 8.9
%% A Mina de Três Fragmentos

%% Dados
m = 0.1;
E = 4000.0;

%% Cálculo
v2 = sqrt(E / (0.5 * m * 8));
v1 = 2 * v2;
v3 = sqrt(3) * v2;

p = m * (v1 * [-1, 0] ...
        + v2 * [cosd(60), sind(60)] ...
        + v3 * [cosd(-30), sind(-30)]);

%% Resultado
fprintf('v1 = %.1f m/s; v2 = %.1f m/s; v3 = %.1f m/s\n', v1, v2, v3);
fprintf('momento total = [%.9f, %.9f] kg.m/s (aprox. zero)\n', p(1), p(2));
