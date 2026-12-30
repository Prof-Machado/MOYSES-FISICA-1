%% Problema 3.22 -- Rodas Ligadas Por Correia

%% Dados
rpm1 = 540;
R1 = 0.30;
R2 = 0.20;

%% Calculo
w1 = 2*rpm1*2*pi/60;
v = w1*R1;
w2 = v/R2;

%% Resultado
fprintf('w1 = %.1f rad/s\n', w1);
fprintf('v  = %.2f m/s\n', v);
fprintf('w2 = %.1f rad/s = %.0f rpm\n', w2, w2*60/(2*pi));
