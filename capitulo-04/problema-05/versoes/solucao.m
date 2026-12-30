%% Problema 4.5 -- Tres Fios No Teto
% Moyses Nussenzveig, Fisica Basica 1 (4a ed.)

%% Dados
g = 9.8;
m1 = 100; m2 = 300;

%% Calculo
T1 = m1 * g / sind(30);
T2 = T1 * cosd(30);
theta = atan2d(m2 * g, T2);
T3 = hypot(T2, m2 * g);

%% Resultado
fprintf('T1 = %.0f N, T2 = %.0f N, T3 = %.0f N, theta = %.2f graus\n', T1, T2, T3, theta);
