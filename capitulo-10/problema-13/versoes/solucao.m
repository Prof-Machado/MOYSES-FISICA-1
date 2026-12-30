%% Problema 10.13 - Campo Dentro de uma Camada Esférica

%% Dados (unidades com rho*G = 1)
a = 1.0;
k = 4/3 * pi;
r = 1.05 * a;       % ponto próximo da face interna, b = 1,05a

%% Cálculo
g_exato = k * (r - a^3 / r^2);
g_linear = 4 * pi * (r - a);

%% Resultado
fprintf('b = 1,05a: exato = %.4f; linear 4*pi*(r-a) = %.4f\n', g_exato, g_linear);
