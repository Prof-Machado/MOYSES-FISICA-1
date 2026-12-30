%% Problema 13.7 - A superficie da agua no balde girante

%% Dados
g = 9.8; w = 8.0; R = 0.15;

%% Calculo
desnivel = w^2*R^2/(2*g);

%% Resultado
fprintf('omega = %.1f rad/s: desnivel borda-centro = %.2f cm\n', w, desnivel*100);
