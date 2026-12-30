%% Problema 13.1 - O cacador e o macaco, visto pelo macaco

%% Dados
g = 9.8; v0 = 40.0; l = 30.0; ang = deg2rad(35);

%% Trajetorias no referencial do cacador
t = linspace(0, l/v0, 100);
xb = v0*cos(ang)*t;
yb = v0*sin(ang)*t - g*t.^2/2;
xm = l*cos(ang)*ones(size(t));
ym = l*sin(ang) - g*t.^2/2;

%% Resultado
tempoQueda = l/v0;
distFinal = hypot(xb(end) - xm(end), yb(end) - ym(end));

fprintf('t = l/v0 = %.3f s\n', tempoQueda);
fprintf('distancia final bala-macaco = %.2e m\n', distFinal);
