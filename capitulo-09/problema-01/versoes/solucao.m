%% Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 9.1 · Forças Impulsivas

%% Dados
nomes = {'(a) tênis', '(b) pênalti', '(c) salto', '(d) carro'};
m  = [0.06, 0.45, 80, 1500];
v  = [40, 20, sqrt(2 * 9.8 * 2.5), 60 / 3.6];
dt = [0.005, 0.01, 0.01, 0.1];

%% Cálculo
p = m .* v;
F = p ./ dt;
Fkgf = F / 9.8;

%% Resultado
for k = 1:numel(nomes)
    fprintf('%s: dp = %.1f, F = %.0f N = %.0f kgf\n', nomes{k}, p(k), F(k), Fkgf(k));
end
