%% Problema 6.4 - Polia Movel e Polia Fixa

%% Dados
g = 9.8;
m1 = 1.0;
m2 = 2.0;

%% Sistema de Newton
A = [m2, 1, 0; 0, -2, m1; -0.5, 0, 1];
b = [m2 * g; -m1 * g; 0];
sol = A \ b;
a2 = sol(1);
T = sol(2);
a1 = sol(3);

%% Verificacao pela energia
x2 = 1.0;
v2 = sqrt(4 * g * x2 / 3);
v1 = v2 / 2;

%% Resultado
fprintf('Newton: a2 = %.3f (2g/3 = %.3f), a1 = %.3f (g/3), T = %.3f N\n', a2, 2 * g / 3, a1, T);
fprintf('energia, x2 = 1 m: v2 = %.3f m/s, v1 = %.3f m/s\n', v2, v1);
