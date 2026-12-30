%% Moyses Nussenzveig, Fisica Basica 1 (4a ed.) - Problema 9.12
%% Deflexao De 60 Graus No Cm

%% Dados
v0 = 1.0;
chi = deg2rad(60);   % desvio no referencial do centro de massa

%% Calculo
v1 = v0/2 * [1 + cos(chi), sin(chi)];    % particula incidente, no lab
v2 = v0/2 * [1 - cos(chi), -sin(chi)];   % particula alvo, no lab

theta1 = atan2d(v1(2), v1(1));
theta2 = atan2d(v2(2), v2(1));

%% Resultado
fprintf('theta1 = %.1f graus, v1 = %.4f v0\n', theta1, hypot(v1(1), v1(2)));
fprintf('theta2 = %.1f graus, v2 = %.4f v0\n', theta2, hypot(v2(1), v2(2)));
