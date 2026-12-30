%% Problema 10.15 - Energia Própria de uma Esfera

%% Dados
G = 1.0; M = 1.0; R = 1.0;

%% Cálculo: U = integral de 0 a R de -3*G*M^2/R^6 * r^4 dr
U = integral(@(r) -3 * G * M^2 / R^6 * r.^4, 0, R);

%% Resultado
fprintf('U numérico = %.6f; -3/5 = %.6f\n', U, -0.6);
