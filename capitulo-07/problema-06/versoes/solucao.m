% Moysés Nussenzveig, Física Básica 1 (4a ed.) - Problema 7.6
% Corpo no Aro Preso a uma Mola

%% Dados
m = 0.3; R = 1.0; k = 200.0; g = 9.8;

%% Geometria
A = [R * sind(60), -R * cosd(60)];
C = [0, R];
dL = 2*R - norm(A - C);      % compressão da mola em B
h = R * (1 - cosd(60));      % altura de queda

%% Energias
Uel = 0.5 * k * dL^2;
Ug = m * g * h;
E = Uel + Ug;
v = sqrt(2 * E / m);

%% Resultado
fprintf('CA = %.4f m, compressão = %.4f m\n', norm(A - C), dL);
fprintf('Uel = %.3f J, Ug = %.3f J\n', Uel, Ug);
fprintf('v_B = %.2f m/s\n', v);
