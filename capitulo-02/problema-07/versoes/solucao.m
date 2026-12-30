%% Problema 2.7 - Distancia de Parada

%% Dados
tr = 0.7;        % tempo de reacao, s
a  = 6.0;        % desaceleracao de frenagem, m/s^2
L  = 4.0;        % comprimento do carro, m
v_kmh = [30, 60, 90];

%% Calculo
v = v_kmh / 3.6;
d1 = v * tr;
d2 = v.^2 / (2 * a);
d_total = d1 + d2;
carros = d_total / L;

%% Resultado
fprintf('%-10s %-12s %-12s %-12s %-10s\n', 'v', 'reacao', 'frenagem', 'd total', 'carros');
for k = 1:numel(v_kmh)
    fprintf('%6d km/h  %8.1f m   %8.1f m   %8.1f m   %6.1f\n', ...
        v_kmh(k), d1(k), d2(k), d_total(k), carros(k));
end
