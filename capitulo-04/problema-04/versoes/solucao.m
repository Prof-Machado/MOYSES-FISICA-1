%% Problema 4.4 -- No Entre Duas Polias
% Moyses Nussenzveig, Fisica Basica 1 (4a ed.)

%% Dados
t1 = atan(0.75);
t2 = pi/2 - t1;

%% Calculo
horiz1 = 1.5 * cos(t1);
horiz2 = 2.0 * cos(t2);
vert = 1.5 * sin(t1) + 2.0 * sin(t2);

%% Resultado
fprintf('theta1 = %.2f, theta2 = %.2f graus\n', rad2deg(t1), rad2deg(t2));
fprintf('horizontal: %.4f = %.4f; vertical: %.4f = 2.5\n', horiz1, horiz2, vert);
