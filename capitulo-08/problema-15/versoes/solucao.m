%% Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 8.15 · O Empuxo Do Avião A Jato

%% Dados
mdot = 150 * 1.3;
v = 900 / 3.6;
u = 600.0;

%% Cálculo
F = mdot * (u - v);
P = F * v;

%% Resultado
fprintf('(a) F = %.0f N = %.0f kgf\n', F, F / 9.8);
fprintf('(b) P = %.3e W = %.0f hp\n', P, P / 746);
