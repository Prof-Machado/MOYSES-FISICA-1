%% Dados
g = 9.8; y0 = 1.5; x = 15.0; th = deg2rad(30);

%% Cálculo
v0 = sqrt(g*x^2 / (2*cos(th)^2 * (y0 + x*tan(th))));
H = y0 + (v0*sin(th))^2 / (2*g);

%% Resultado
fprintf('(a) v0 = %.2f m/s\n', v0);
fprintf('(b) H = %.2f m\n', H);
