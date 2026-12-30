%% Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 12.7
%% A Bala no Tampo Giratório

%% Dados
M = 5.0; R = 0.4; m = 0.01; v = 300.0;

%% Conservação do momento angular: m*v*R = I_final*omega
I_final = 0.5 * M * R^2 + m * R^2;
omega = m * v * R / I_final;
omega_aprox = 2 * m * v / (M * R);

%% (b) fração de energia cinética perdida
Kf = 0.5 * I_final * omega^2;
Ki = 0.5 * m * v^2;
perdida = 1 - Kf / Ki;
perdida_aprox = 1 - 2 * m / M;

%% Resultado
fprintf('omega = %.4f (aprox %.4f)\n', omega, omega_aprox);
fprintf('fracao perdida = %.5f (aprox %.5f)\n', perdida, perdida_aprox);
