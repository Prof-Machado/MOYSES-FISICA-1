%% Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 12.6
%% A Porta Empurrada

%% Dados
M = 15.0; w = 0.7; m = 1.0; v = 2.5;

%% Momento angular: m*v*w = I*omega, com I da porta em torno da dobradiça
I = M * w^2 / 3;
omega = m * v * w / I;

%% Tempo para girar 90 graus (pi/2 rad)
t = (pi / 2) / omega;

%% Resultado
fprintf('I = %.3f; omega = %.4f rad/s; t = %.2f s\n', I, omega, t);
