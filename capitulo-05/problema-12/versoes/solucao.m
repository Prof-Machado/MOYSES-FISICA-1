%% Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 5.12
%  Blocos Em Dois Planos Inclinados

%% Dados
g  = 9.8;
m1 = 20.0; m2 = 40.0; m3 = 60.0;
s30 = sind(30); s60 = sind(60);

%% Cálculo
a  = (m3 * g * s60 - (m1 + m2) * g * s30) / (m1 + m2 + m3);
T1 = m1 * (g * s30 + a);
T3 = m3 * (g * s60 - a);

verificacao = (T3 - T1 - m2 * g * s30) - m2 * a;   % deve ser ~0 (equilíbrio de m2)

%% Resultado
fprintf('a  = %.3f m/s^2\n', a);
fprintf('T1 = %.1f N\n', T1);
fprintf('T2 = T3 = %.1f N\n', T3);
fprintf('verificação (m2): %.2e\n', verificacao);
