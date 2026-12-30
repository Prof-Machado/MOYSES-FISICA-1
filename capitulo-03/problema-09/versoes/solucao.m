%% Dados
g = 9.8;

%% Cálculo
A = hypot(14.5 + 1, 8);
vy = sqrt(2*g*20);
T = 2*vy/g;
vh = A/T;
theta = atan2d(vy, vh);
v = hypot(vy, vh);

%% Resultado
fprintf('alcance = %.2f m, T = %.2f s, vh = %.2f m/s\n', A, T, vh);
fprintf('(a) theta = %.1f graus\n', theta);
fprintf('(b) v = %.1f m/s = %.1f km/h\n', v, v*3.6);
fprintf('(c) T = %.2f s\n', T);
