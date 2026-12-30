%% Problema 13.8 - O desvio do fio de prumo

%% Dados
w = 7.29e-5; R = 6.37e6; g = 9.8;

%% Calculo
lambdaMax = 45;
deltaMax = rad2deg(w^2*R/(2*g)*sin(2*deg2rad(lambdaMax)));

%% Resultado
fprintf('delta max = %.4f graus em lambda = %d\n', deltaMax, lambdaMax);
