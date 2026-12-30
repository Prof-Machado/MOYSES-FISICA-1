%% Moyses Nussenzveig, Fisica Basica 1 (4a ed.) - Problema 9.13
%% Atomo Contra Molecula De Hidrogenio

%% Dados
v = 1.0;
c = cosd(45);   % angulo de espalhamento do atomo incidente, no lab

%% Calculo
v1 = (sqrt(2) + sqrt(14)) / 6 * v;   % velocidade do atomo apos o choque

p2 = [v - v1 * c, -v1 * c];          % 2 m v2 / m, conservacao de momento
v2 = hypot(p2(1), p2(2)) / 2;
phi = atan2d(p2(2), p2(1));

energia = v1^2 + 2 * v2^2;           % deve valer v^2 = 1 (conservacao)

%% Resultado
fprintf('v1 = %.4f v\n', v1);
fprintf('v2 = %.4f v\n', v2);
fprintf('phi = %.1f graus\n', phi);
fprintf('energia (conferencia) = %.6f\n', energia);
