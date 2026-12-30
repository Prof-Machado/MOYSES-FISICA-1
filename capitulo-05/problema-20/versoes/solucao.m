%% Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 5.20
%  Elétrons Entre Placas Defletoras

%% Dados
e = 1.602e-19; me = 9.109e-31; v0 = 3e6;
L = 0.02; E = 1e3;   % comprimento das placas (m) e campo elétrico (V/m)

%% Cálculo
t  = L / v0;
vy = e * E / me * t;
theta = atan2(vy, v0);
v  = hypot(v0, vy);

%% Resultado
fprintf('t     = %.3e s\n', t);
fprintf('vy    = %.3e m/s\n', vy);
fprintf('theta = %.1f graus\n', rad2deg(theta));
fprintf('v     = %.3e m/s\n', v);
