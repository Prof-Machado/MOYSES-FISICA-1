%% Problema 6.6 - O Pao na Balanca

%% Dados
m = 0.5;
g = 9.8;
k = m * g / 0.01;

%% Calculo
y = (m * g + sqrt((m * g)^2 + 2 * k * m * g * 1.0)) / k;

%% Resultado
fprintf('k = %.0f N/m\n', k);
fprintf('y = %.1f cm\n', y * 100);
