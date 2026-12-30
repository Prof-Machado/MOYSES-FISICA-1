%% Problema 2.6 - Aceleracao Crescente a = bt

%% Dados
b = 0.5;
t = 10.0;

%% Calculo simbolico
syms tau real
v_expr = int(b * tau, tau);          % v(t) = (b/2) t^2
x_expr = int(v_expr, tau);           % x(t) = (b/6) t^3

v_fun = matlabFunction(v_expr);
x_fun = matlabFunction(x_expr);

v10 = v_fun(t);
x10 = x_fun(t);

%% Resultado
fprintf('v(t) = %s\n', char(v_expr));
fprintf('x(t) = %s\n', char(x_expr));
fprintf('v(10) = %.0f m/s, x(10) = %.1f m\n', v10, x10);
