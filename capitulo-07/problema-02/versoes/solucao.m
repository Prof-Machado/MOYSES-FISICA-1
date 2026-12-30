% Moysés Nussenzveig, Física Básica 1 (4a ed.) - Problema 7.2
% Trabalho da Força Magnética

%% Dados
v = [3.0, 1.0, 0.0];
B = [0.0, 0.0, 2.0];
q = 1.5;

%% Cálculo
F = q * cross(v, B);
produto = dot(F, v);

%% Resultado
fprintf('F = [%.3f, %.3f, %.3f] N\n', F);
fprintf('F . v = %.4f\n', produto);
fprintf('Como F é sempre perpendicular a v (F = q v x B), W = 0\n');
