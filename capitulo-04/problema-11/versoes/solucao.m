%% Problema 4.11 -- Bloco Puxado Por Corda Com Massa
% Moyses Nussenzveig, Fisica Basica 1 (4a ed.)

%% Dados
F = 10.0; M = 5.0;
massas = [1.0, 0.1, 0.001];

%% Calculo e resultado
for m = massas
    a = F / (M + m);
    T = F * M / (M + m);
    fprintf('m = %g: a = %.4f, T = %.4f  (F = %g)\n', m, a, T, F);
end
