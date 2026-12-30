%% Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 11.6 · O Potencial Efetivo

%% Dados
% Unidades: GMm = 1, l^2/m = 1
r = linspace(0.3, 6, 400);

%% Cálculo
U   = -1 ./ r;
cen = 1 ./ (2 * r.^2);
Vef = U + cen;

[Vmin, idx] = min(Vef);

%% Resultado
fprintf('mínimo de V_ef em r = %.2f (esperado 1,00), V = %.3f\n', r(idx), Vmin);
