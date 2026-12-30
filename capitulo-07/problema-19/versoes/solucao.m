%% Problema 7.19 - O Esquimó e o Iglu

%% Dados
g = 9.8; r = 3.0;

%% Ponto de descolamento (N = 0 na calota)
ph = acos(2/3);
v0 = sqrt(2*g*r*(1 - cos(ph)));
x0 = r*sin(ph); y0 = r*cos(ph);
vx = v0*cos(ph); vy = v0*sin(ph);

%% Queda livre até o solo (y = 0)
t = (-vy + sqrt(vy^2 + 2*g*y0))/g;
x = x0 + vx*t;

%% Resultado
fprintf('(a) y0 = %.2f m\n', y0);
fprintf('(b) v0 = %.2f m/s, t = %.3f s, x = %.3f m, d = %.3f m\n', v0, t, x, x - r);
