%% Problema 11.15 - Impulso Numa Armacao Quadrada

%% Dados
m  = 1.0;
l  = 1.0;
Pm = 1.0;

%% Calculo
r = l / sqrt(2);          % distancia do centro ao vertice atingido
V = Pm / (4 * m);         % velocidade do CM apos o impulso
w = Pm * r / (4 * m * r^2);
w_formula = Pm / (2 * sqrt(2) * m * l);

%% Resultado
fprintf('V     = %.3f (unidades de l/tempo)\n', V);
fprintf('omega = %.4f\n', w);
fprintf('omega (formula fechada P/(2*sqrt(2)*m*l)) = %.4f\n', w_formula);
