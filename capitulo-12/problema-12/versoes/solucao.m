%% Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 12.12
%% Disco no Plano Puxado por Fita

%% Dados
m = 2.0; mp = 1.5; th = deg2rad(25); g = 9.8;

%% (a) aceleração do sistema (disco rola sem deslizar, puxado por massa mp)
a = g * (mp - m / 2 * sin(th)) / (mp + 3 * m / 8);

%% (b) tração na fita que liga as massas
T = mp * (g - a);

%% Fórmula fechada para conferência de T
T_formula = m * mp * g * (0.75 + sin(th)) / (2 * mp + 0.75 * m);

%% Força de atrito no disco e conferência da equação de translação
f = T - m * a / 4;
residuo = T + f - m * g * sin(th);
lado_direito = m * a / 2;

%% Resultado
fprintf('(a) a = %.4f\n', a);
fprintf('(b) T = %.4f (formula %.4f)\n', T, T_formula);
fprintf('confere translacao: %.4f = %.4f\n', residuo, lado_direito);
