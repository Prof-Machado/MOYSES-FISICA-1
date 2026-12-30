%% Problema 13.10 - Deflexao gravitacional da luz

%% Dados
G = 6.674e-11; M = 1.99e30; R = 6.95e8; c = 2.998e8; l = 1e7;

%% Calculo
g = G*M/R^2;
theta = G*M*l/(2*(c*R)^2);

%% Resultado
fprintf('g = %.1f m/s^2\n', g);
fprintf('theta = %.2e rad = %.1e segundos de arco\n', theta, rad2deg(theta)*3600);
