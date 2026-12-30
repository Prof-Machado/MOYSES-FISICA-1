%% Problema 7.20 - O Looping

%% Dados
R = 1.0;

%% Ângulo que falta até o topo: cos(theta) = 2(h - R)/(3R)
theta_2R  = acosd(2*(2*R - R)/(3*R));
theta_lim = 90;
theta_25R = 0;

%% Resultado
fprintf('h = 2R: theta = %.1f graus\n', theta_2R);
fprintf('h -> R: theta -> %d graus\n', theta_lim);
fprintf('h = 2,5R: theta = %d graus\n', theta_25R);
