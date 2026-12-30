% Moysés Nussenzveig, Física Básica 1 (4a ed.) - Problema 7.11
% Escapar da Terra

%% Dados
G = 6.674e-11; M = 5.972e24; R = 6.371e6; m = 1.0;

%% Cálculo (integral numérica de R a 1e6*R da força gravitacional)
r = geospace(R, 1e6*R, 200001);
f = G*M*m ./ r.^2;
Wn = trapz(r, f);

Wteorico = G*M*m/R;
mgR = (G*M/R^2) * m * R;

%% Resultado
fprintf('integral numérica = %.4e J\n', Wn);
fprintf('GMm/R = %.4e J\n', Wteorico);
fprintf('mgR = %.4e J\n', mgR);

%% Funções locais
function v = geospace(a, b, n)
    v = exp(linspace(log(a), log(b), n));
end
