%% Problema 13.9 - Coriolis numa massa de ar

%% Dados
m = 1.29; v = 45/3.6; w = 7.29e-5; lam = deg2rad(45);

%% Calculo
F = 2*m*w*v*sin(lam);
r = v/(2*w*sin(lam));

%% Resultado
fprintf('(a) F = %.3e N\n', F);
fprintf('(b) r = %.0f km\n', r/1e3);
