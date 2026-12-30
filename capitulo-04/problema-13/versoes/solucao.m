%% Problema 4.13 -- Pendulo No Dispositivo Giratorio
% Moyses Nussenzveig, Fisica Basica 1 (4a ed.)

%% Dados
g = 9.8; d = 0.10; l = 0.20; m = 0.05; th = deg2rad(30);

%% Calculo
w = sqrt(g * tan(th) / (d + l * sin(th)));
T = m * g / cos(th);
ladoEsq = T * sin(th);
ladoDir = m * w^2 * (d + l * sin(th));

%% Resultado
fprintf('exemplo: omega = %.3f rad/s, T = %.4f N\n', w, T);
fprintf('conferencia: T sen(theta) = %.5f = m w^2 r = %.5f\n', ladoEsq, ladoDir);
