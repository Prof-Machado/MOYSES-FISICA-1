%% Problema 1.7 - Luz do Sol ate a Terra e Plutao
clear; clc;

%% Dados
c = 3.00e8;    % m/s, velocidade da luz
UA = 1.496e11; % m, unidade astronomica
nomes = {'Terra', 'Plutao'};
distancias = [1.0, 39.5] * UA;

%% Calculo e resultado
for i = 1:numel(nomes)
    d = distancias(i);
    t = d / c;
    if t < 3600
        tempoStr = sprintf('%.1f min', t/60);
    else
        tempoStr = sprintf('%.1f h', t/3600);
    end
    fprintf('%s: d = %.2e m, t = %.2e s (%s)\n', nomes{i}, d, t, tempoStr);
end
