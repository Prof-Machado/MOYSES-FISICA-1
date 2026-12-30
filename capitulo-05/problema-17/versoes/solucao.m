%% Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 5.17
%  Curva Sem Derrapar

%% Dados
mu = 0.6; g = 9.8; R = 30;

%% Cálculo
v_max = sqrt(mu * g * R);

%% Resultado
fprintf('v = %.2f m/s\n', v_max);
fprintf('  = %.1f km/h\n', v_max * 3.6);
