%% Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 5.18
%  Sobrelevação Do Trilho

%% Dados
v = 30 / 3.6;   % km/h -> m/s
R = 100; g = 9.8; d = 100;   % bitola em cm

%% Cálculo
tan_theta = v^2 / (R * g);
h = d * sin(atan(tan_theta));

%% Resultado
fprintf('tan(theta) = %.4f\n', tan_theta);
fprintf('h          = %.2f cm\n', h);
