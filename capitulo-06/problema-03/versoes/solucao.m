%% Problema 6.3 - Particula no Trilho

%% Dados
coef = [1, 8, -9];

%% Calculo
r = roots(coef);
xv = -4;
vmax = sqrt(9 - 8 * xv - xv^2);

%% Resultado
fprintf('raizes de x^2 + 8x - 9: %.4f, %.4f\n', r(1), r(2));
fprintf('v maxima = %.3f m/s em x = %.2f m\n', vmax, xv);
