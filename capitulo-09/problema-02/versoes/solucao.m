%% Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 9.2 · O Modelo Corpuscular Da Luz

%% Dados
v1 = 1.0;
v2 = 1.33;
theta1 = deg2rad(40);

%% Cálculo
% Conservação da componente tangencial do momento: v1 sin(theta1) = v2 sin(theta2)
theta2 = asin(v1 * sin(theta1) / v2);
n12 = sin(theta1) / sin(theta2);

%% Resultado
fprintf('theta2 = %.2f graus; sin t1/sin t2 = %.3f = v2/v1 = %.3f\n', ...
    rad2deg(theta2), n12, v2 / v1);
fprintf('v1 sin(theta1) = v2 sin(theta2)  (componente tangencial conservada)\n');
fprintf('n12 = sin(theta1)/sin(theta2) = v2/v1: maior na água\n');
