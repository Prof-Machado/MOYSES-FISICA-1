%% Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 5.13
%  Bloco Na Prancha Inclinada

%% Dados
g = 9.8;
th = asin(1.03 / 2);   % ângulo de equilíbrio iminente (velocidade constante)
a  = 2 * 2 / 2.2^2;    % aceleração observada no segundo trecho (a = 2*L/t^2)

%% Cálculo
mu_e = tan(th);
mu_c = (sin(th) - a / g) / cos(th);

%% Resultado
fprintf('theta = %.1f graus\n', rad2deg(th));
fprintf('mu_e  = %.3f\n', mu_e);
fprintf('a     = %.4f m/s^2\n', a);
fprintf('mu_c  = %.3f\n', mu_c);
