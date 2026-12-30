%% Problema 6.11 - O Poco de Potencial

%% Dados (exemplo numerico)
m = 1.0;
l = 2.0;
E = 5.0;
V0 = 3.0;

%% Calculo
v = sqrt(2 * (E - V0) / m);
tau = 2 * l / v;

%% Resultado
fprintf('exemplo: v = %.3f, 2l/v = %.4f, l*sqrt(2m/(E-V0)) = %.4f\n', v, tau, l * sqrt(2 * m / (E - V0)));
