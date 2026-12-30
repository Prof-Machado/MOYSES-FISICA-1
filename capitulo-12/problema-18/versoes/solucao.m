%% Problema 12.18 - A Precessão Do Giroscópio

%% Dados
g = 9.8;
l = 0.05;
R = 0.05;
w = 1500 * 2*pi/60;

%% Cálculo
Omega = 2*g*l / (R^2 * w);
Omega_rpm = Omega * 60/(2*pi);

%% Resultado
fprintf('omega = %.2f rad/s\n', w);
fprintf('Omega = %.3f rad/s = %.1f rpm\n', Omega, Omega_rpm);
