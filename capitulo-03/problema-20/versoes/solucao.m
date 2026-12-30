%% Problema 3.20 -- A Ultracentrifuga

%% Dados
g = 9.8;
rpm = 50000;
r = 0.20;

%% Calculo
w = rpm*2*pi/60;
a = w^2*r;

%% Resultado
fprintf('omega = %.0f rad/s\n', w);
fprintf('a = %.3e m/s^2\n', a);
fprintf('a/g = %.2e\n', a/g);
