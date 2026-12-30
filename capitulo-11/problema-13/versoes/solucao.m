%% Problema 11.13 - Duas Massas Numa Mola

%% Dados
m = 1.0; v0 = 1.0; l0 = 1.0;
k = 6 * m * v0^2 / l0^2;

%% Calculo
% Momento angular: v_theta = 2*v0 (constante, independe de k)
v_theta = 2 * v0;

% Energia: K_total = m*v0^2 + (1/2)*k*l0^2 na separacao maxima,
% onde v_r = 0 e v_theta = v0 (configuracao inicial equivalente).
v_r2 = (m * v0^2 + 0.5 * k * l0^2) / m - v_theta^2;

%% Resultado
fprintf('v_theta = %.4f\n', v_theta);
fprintf('v_r^2   = %.6f\n', v_r2);
