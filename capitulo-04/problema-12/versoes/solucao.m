%% Problema 4.12 -- Disco Puxado Por Um Peso
% Moyses Nussenzveig, Fisica Basica 1 (4a ed.)

%% Dados
g = 9.8; m = 1.0;
massasPendentes = [0.5, 0.05, 0.005];

%% Calculo e resultado
for mp = massasPendentes
    a = mp * g / (m + mp);
    T = m * a;
    fprintf('m'' = %g: a = %.5f (aprox %.5f), T = %.5f (peso %.5f)\n', ...
        mp, a, mp/m*g, T, mp*g);
end
