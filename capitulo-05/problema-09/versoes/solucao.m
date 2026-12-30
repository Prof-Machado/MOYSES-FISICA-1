%% Problema 5.9 -- Maquina de Atwood
% Moyses Nussenzveig, Fisica Basica 1 (4a ed.)

%% Dados
g = 9.8; M = 3.0; m = 2.0;

%% Calculo
% Mg - T = Ma  e  T - mg = ma
a = (M - m) / (M + m) * g;
T = 2 * m * M / (M + m) * g;

%% Resultado
fprintf('a = %.3f m/s^2\n', a);
fprintf('T = %.3f N\n', T);
fprintf('conferencia: Mg - T = %.3f = Ma = %.3f\n', M * g - T, M * a);
