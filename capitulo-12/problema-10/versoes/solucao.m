%% Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 12.10
%% Plano Inclinado com Polia

%% Dados
m = 2.0; mp = 3.0; M = 1.0; th = deg2rad(30); h = 1.5; g = 9.8;

%% Conservação de energia
v = sqrt(2 * g * h * (mp - m * sin(th)) / (m + mp + M / 2));

%% Conferência por dinâmica (aceleração constante)
a = g * (mp - m * sin(th)) / (m + mp + M / 2);
v_dinamica = sqrt(2 * a * h);

%% Resultado
fprintf('v = %.4f m/s; por dinamica sqrt(2ah) = %.4f\n', v, v_dinamica);
