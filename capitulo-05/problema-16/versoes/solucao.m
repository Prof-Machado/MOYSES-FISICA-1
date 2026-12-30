%% Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 5.16
%  A Centrífuga Do Parque

%% Dados
g = 9.8; mu = 0.5; R = 2;

%% Cálculo
omega = sqrt(g / (mu * R));   % atrito estático sustenta o peso: mu m omega^2 R = m g
rpm = omega * 60 / (2 * pi);

%% Resultado
fprintf('omega = %.3f rad/s\n', omega);
fprintf('      = %.1f rpm\n', rpm);
