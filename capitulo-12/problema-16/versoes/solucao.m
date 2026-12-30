%% Problema 12.16 - O Ioiô Puxado

%% Dados
M = 0.2;
r = 0.01;
R = 0.03;
F = 0.5;
I = 0.5 * M * R^2;
phi = linspace(0, 89, 400);

%% Cálculo
alfa = F * (r - R*cosd(phi)) / (I + M*R^2);
phi0 = acosd(r/R);
alfa80 = F * (r - R*cosd(80)) / (I + M*R^2);

%% Resultado
fprintf('phi0 = %.2f graus\n', phi0);
fprintf('alfa(0) = %.2f rad/s^2\n', alfa(1));
fprintf('alfa(80) = %.2f rad/s^2\n', alfa80);
