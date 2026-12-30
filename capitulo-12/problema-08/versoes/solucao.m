%% Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 12.8
%% O Alçapão que Cai

%% Dados
g = 9.8; a = 0.8;

%% Conservação de energia: M g a/2 = (1/2)(1/3 M a^2) omega^2
omega = sqrt(3 * g / a);

%% Conferência energética
E_potencial = g * a / 2;
E_cinetica = a^2 * omega^2 / 6;

%% Resultado
fprintf('a = %.1f m: omega = %.3f rad/s; energia: %.4f = %.4f\n', a, omega, E_potencial, E_cinetica);
fprintf('M g (a/2) = (1/2)(1/3 M a^2) omega^2 => omega = sqrt(3g/a)\n');
