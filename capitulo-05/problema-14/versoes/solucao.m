%% Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 5.14
%  Bloquinho Sobre A Prancha

%% Dados
g = 9.8;
m = 0.1; M = 0.5; L = 2.0;

%% Cálculo
Fmax = (M + m) * 0.4 * g;         % força máxima sem deslizamento relativo
ab = 0.35 * g;                    % aceleração do bloquinho (atrito cinético)
ap = (3 - 0.35 * m * g) / M;      % aceleração da prancha com F = 3 N
t  = sqrt(2 * L / (ap - ab));     % tempo para o bloquinho cair da prancha

%% Resultado
fprintf('Fmax = %.3f N\n', Fmax);
fprintf('ab   = %.2f m/s^2\n', ab);
fprintf('ap   = %.2f m/s^2\n', ap);
fprintf('t    = %.2f s\n', t);
