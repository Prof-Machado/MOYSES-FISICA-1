%% Problema 4.2 -- O Acrobata Na Corda Bamba
% Moyses Nussenzveig, Fisica Basica 1 (4a ed.)

%% Dados
m = 60.0; g = 9.8;
s = 0.30 / 10.0;

%% Calculo
T = m * g / (2 * s);

%% Resultado
fprintf('sen(alfa) = %.2f, T = %.0f N = %.0f kgf = %.1f pesos\n', s, T, T/g, T/(m*g));
