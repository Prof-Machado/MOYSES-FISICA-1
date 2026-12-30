%% Problema 3.18 -- Os Ponteiros Do Relogio

%% Dados
nomes = {'segundos', 'minutos', 'horas'};
periodos = [60, 3600, 43200];

%% Calculo e Resultado
for k = 1:numel(periodos)
    T = periodos(k);
    w = 2*pi/T;
    fprintf('%-9s: T = %6d s, omega = %.3e rad/s\n', nomes{k}, T, w);
end
