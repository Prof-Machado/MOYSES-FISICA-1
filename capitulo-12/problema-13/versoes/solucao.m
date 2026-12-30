%% Problema 12.13 - A Haste Que Cai

%% Dados
g = 9.8;
d = 1.0;
theta = linspace(0, pi/2, 300);

%% Cálculo
omega = sqrt(24*g/(7*d) * sin(theta));
alfa  = 12*g/(7*d) * cos(theta);

%% Verificação: d(1/2 omega^2)/dtheta = alfa
dEc = gradient(0.5*omega.^2, theta);

%% Resultado
fprintf('theta = 90 graus: omega = %.3f rad/s\n', omega(end));
fprintf('theta = 0 graus: alfa = %.3f rad/s^2\n', alfa(1));
fprintf('verificacao (derivada): %.4f = %.4f\n', dEc(151), alfa(151));
