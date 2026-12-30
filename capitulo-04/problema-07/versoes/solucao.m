%% Problema 4.7 -- O Salto Da Pulga
% Moyses Nussenzveig, Fisica Basica 1 (4a ed.)

%% Dados
m_kg = 2e-6; H = 0.50; s = 1e-3;

%% Calculo
razao = 1 + H / s;

%% Resultado
fprintf('N = %.0f mg = %.2e kgf\n', razao, razao * m_kg);
