%% Problema 12.19 - O Pião Cônico

%% Dados
M = 0.3;
R = 0.04;
h = 0.12;
g = 9.8;
w = 300.0;
theta = deg2rad(30);

%% Cálculo
zcm_h = 3/4;                       % z_cm = (3/4) h, de int z^2 dm / int dm
Omega = 5*g*h / (2*w*R^2);
F = 0.75 * M * Omega^2 * h * sin(theta);

%% Resultado
fprintf('(a) z_cm/h = %.4f\n', zcm_h);
fprintf('(d) Omega = %.2f rad/s; F = %.3f N\n', Omega, F);
