%% Problema 4.9 -- Carro Sem Freio Na Ladeira
% Moyses Nussenzveig, Fisica Basica 1 (4a ed.)

%% Dados
g = 9.8; sinAlfa = 25/100; L = 100;

%% Calculo
v = sqrt(2 * g * sinAlfa * L);

%% Resultado
fprintf('v = %.2f m/s = %.1f km/h\n', v, v * 3.6);
