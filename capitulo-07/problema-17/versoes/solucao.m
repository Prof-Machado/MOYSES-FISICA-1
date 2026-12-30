%% Problema 7.17 - Bloco, Rampa e Mola

%% Dados
m = 10.0; g = 9.8; k = 800.0; d = 2.0;
muc = 0.5; mue = 0.8;
a = deg2rad(45);

%% Compressão da mola (balanço de energia até parar)
f = m*g*(sin(a) - muc*cos(a));
s = (f + sqrt(f^2 + 2*k*f*d))/k;

%% Energia dissipada no trajeto de descida (d + s)
Wd = muc*m*g*cos(a)*(d + s);
dU = m*g*(d + s)*sin(a);

%% Resultado
fprintf('(a) s = %.3f m\n', s);
fprintf('(b) Wd = %.1f J de %.1f J = %.2f\n', Wd, dU, Wd/dU);
fprintf('(c) ks = %.0f N > %.0f N\n', k*s, m*g*(sin(a) + mue*cos(a)));
