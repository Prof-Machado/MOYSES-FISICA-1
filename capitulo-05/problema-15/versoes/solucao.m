%% Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 5.15
%  Equilíbrio No Plano De 45°

%% Dados
M = 10.0; mu = 0.5; alpha = deg2rad(45);

%% Cálculo
m_min = M * (sin(alpha) - mu * cos(alpha));
m_max = M * (sin(alpha) + mu * cos(alpha));

%% Resultado
fprintf('m min = %.2f kg\n', m_min);
fprintf('m max = %.2f kg\n', m_max);
