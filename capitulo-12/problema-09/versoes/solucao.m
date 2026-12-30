%% Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 12.9
%% A Polia com Massa

%% Dados
m = 2.0; mp = 1.0; M = 1.0; g = 9.8;

%% Sistema linear nas incógnitas [a, T, T']
%% m*a = T' - T ; mp*a = mp*g - T' ; (M/2)*a = T - T'   (equações de Newton)
A = [m, -1, 0; mp, 0, 1; -M/2, -1, 1];
b = [0; mp * g; 0];
sol = A \ b;
a = sol(1); T = sol(2); Tp = sol(3);

%% Fórmulas fechadas para conferência
a_formula = mp * g / (m + mp + M / 2);
T_formula = m * mp * g / (m + mp + M / 2);
Tp_formula = (m + M / 2) * mp * g / (m + mp + M / 2);

%% Resultado
fprintf('a = %.4f (formula %.4f)\n', a, a_formula);
fprintf('T = %.4f (formula %.4f)\n', T, T_formula);
fprintf('Tp = %.4f (formula %.4f)\n', Tp, Tp_formula);
