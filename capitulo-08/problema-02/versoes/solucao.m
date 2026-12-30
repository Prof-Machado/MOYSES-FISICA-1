%% Moysés Nussenzveig, Física Básica 1 (4ª ed.) — Problema 8.2
%% O Recuo do Rifle

%% Dados
m  = 0.015;
v  = 800.0;
M  = 2.0;
dt = 0.05;

%% Cálculo
V = m * v / M;
I = M * V;
F = I / dt;

%% Resultado
fprintf('(a) V = %.2f m/s\n', V);
fprintf('(b) I = %.1f N.s\n', I);
fprintf('(c) F = %.0f N = %.1f kgf\n', F, F / 9.8);
