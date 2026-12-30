%% Problema 3.19 -- Velocidade Devida A Terra

%% Dados
g = 9.8;
nomes = {'Rotacao (Belem)', 'Translacao'};
raios = [6.378e6*cos(deg2rad(1.46)), 1.496e11];
periodos = [86164.0, 3.156e7];

%% Calculo e Resultado
for k = 1:numel(raios)
    v = 2*pi*raios(k)/periodos(k);
    a = v^2/raios(k);
    fprintf('%-18s: v = %.4g m/s, a = %.3e m/s^2 = %.3f%% de g\n', ...
        nomes{k}, v, a, 100*a/g);
end
