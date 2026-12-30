%% Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 5.21
%  Elétron No Campo Da Terra

%% Dados
e = 1.602e-19; me = 9.109e-31; B = 5e-5; V = 250;

%% Cálculo
f = e * B / (2 * pi * me);
v = sqrt(2 * e * V / me);
r = me * v / (e * B);

%% Resultado
fprintf('omega = %.3e rad/s\n', 2 * pi * f);
fprintf('f     = %.3e Hz\n', f);
fprintf('v     = %.3e m/s\n', v);
fprintf('r     = %.3f m\n', r);
