%% Problema 6.13 - Bloco Contra a Mola

%% Dados
m = 5.0;
g = 9.8;
k = 250.0;
v = 1.0;
mc = 0.5;
me = 0.6;

%% Calculo
E0 = 0.5 * m * v^2;
x = (-mc * m * g + sqrt((mc * m * g)^2 + 2 * k * E0)) / k;
Wd = mc * m * g * x;

%% Resultado
fprintf('(a) x = %.2f cm\n', x * 100);
fprintf('(b) kx = %.1f N < %.1f N\n', k * x, me * m * g);
fprintf('(c) %.3f J de %.1f J = %.1f%%\n', Wd, E0, 100 * Wd / E0);
