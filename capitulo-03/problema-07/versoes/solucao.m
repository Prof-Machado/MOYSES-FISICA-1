%% Dados
g = 9.8; h = 60.0; vx = 3.0;

%% Cálculo
t = sqrt(2*h/g);
vy = g*t;
v = hypot(vx, vy);

%% Resultado
fprintf('t = %.2f s, x = %.1f m\n', t, vx*t);
fprintf('v = %.1f m/s = %.0f km/h\n', v, v*3.6);
