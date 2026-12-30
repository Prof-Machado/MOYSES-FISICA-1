%% Problema 13.6 - O bloco na cunha acelerada

%% Dados
g = 9.8;
theta = deg2rad(30);
mu = 0.2;

%% Calculo
A = g*(tan(theta) + mu)/(1 - mu*tan(theta));

%% Resultado
fprintf('theta = 30, mu = 0.2: A = %.2f m/s^2\n', A);
