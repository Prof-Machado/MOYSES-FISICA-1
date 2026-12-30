%% Problema 4.10 -- Escorregadeira E Piscina
% Moyses Nussenzveig, Fisica Basica 1 (4a ed.)

%% Dados
g = 9.8; a = deg2rad(30); L = 3;

%% Calculo
v = sqrt(2 * g * sin(a) * L);
vx = v * cos(a); vy = v * sin(a);
t = (-vy + sqrt(vy^2 + 2 * g * L)) / g;

%% Resultado
fprintf('v = %.3f m/s, t = %.3f s, x = %.2f m\n', v, t, vx * t);
