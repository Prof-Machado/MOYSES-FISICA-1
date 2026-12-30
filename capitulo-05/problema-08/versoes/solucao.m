%% Problema 5.8 -- Associacao de Molas
% Moyses Nussenzveig, Fisica Basica 1 (4a ed.)

%% Dados
k1 = 100.0; k2 = 300.0; F = 6.0;

%% Calculo
% (a) serie: a deformacao total e a soma das deformacoes individuais
x_serie = F / k1 + F / k2;
k_serie = F / x_serie;          % equivalente a k1*k2/(k1+k2)

% (b) paralelo: a deformacao e igual nas duas molas
x_paralelo = F / (k1 + k2);
k_paralelo = F / x_paralelo;    % equivalente a k1+k2

%% Resultado
fprintf('serie:    F/x = %.1f (= k1 k2/(k1+k2) = %.1f)\n', k_serie, k1*k2/(k1+k2));
fprintf('paralelo: F/x = %.1f (= k1+k2 = %.1f)\n', k_paralelo, k1+k2);
