%% Problema 6.5 - O Estilingue

%% Dados
g = 9.8;
X = 5.0;
Y = 2.0;
th = deg2rad(30);
m = 0.05;
k = 2 * 100.0;

%% Calculo
v0 = sqrt(g * X^2 / (2 * cos(th)^2 * (X * tan(th) - Y)));
x = v0 * sqrt(m / k);

%% Resultado
fprintf('v0 = %.2f m/s\n', v0);
fprintf('x = %.1f cm\n', x * 100);
