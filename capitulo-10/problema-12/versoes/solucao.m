%% Problema 10.12 - O Túnel pelo Centro da Terra

%% Dados
g = 9.8; R = 6.37e6;

%% Cálculo
T = 2 * pi * sqrt(R / g);
v = sqrt(g * R);

%% Resultado
fprintf('T = %.0f s = %.1f min; v = %.2f km/s\n', T, T/60, v/1e3);
