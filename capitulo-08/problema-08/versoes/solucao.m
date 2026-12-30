%% Moysés Nussenzveig, Física Básica 1 (4ª ed.) — Problema 8.8
%% O Rojão que Explode

%% Dados
g = 9.8;
H = 25.0;

%% Cálculo (subida até H com angulo de 45 graus, explosao no topo)
v0 = sqrt(2 * g * H) / sind(45);
vx = v0 * cosd(45);
T  = sqrt(2 * H / g);
xe = vx * T;

v1 = (90 - xe) / T;
v2 = (0.15 * vx - 0.10 * v1) / 0.05;
x2 = xe + v2 * T;

d1 = v1 - vx;
d2 = v2 - vx;
E  = 0.5 * 0.10 * d1^2 + 0.5 * 0.05 * d2^2;

%% Resultado
fprintf('vx = %.2f m/s; T = %.3f s\n', vx, T);
fprintf('v1 = %.2f m/s; v2 = %.2f m/s\n', v1, v2);
fprintf('(a) x2 = %.1f m\n', x2);
fprintf('(b) variacoes de velocidade: %.2f e %.2f m/s\n', d1, d2);
fprintf('(c) energia liberada E = %.3f J\n', E);
