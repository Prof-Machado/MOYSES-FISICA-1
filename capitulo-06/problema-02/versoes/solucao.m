%% Problema 6.2 - O Suporte Retirado

%% Dados
g = 9.8;
M = 3.0;
m = 1.0;
d = 2.0;

%% Calculo
v_e = sqrt(2 * (M - m) * g * d / (M + m));
a = (M - m) / (M + m) * g;
v_a = sqrt(2 * a * d);

%% Resultado
fprintf('(a) v = %.3f m/s\n', v_e);
fprintf('(b) a = %.2f m/s^2, v = %.3f m/s\n', a, v_a);
