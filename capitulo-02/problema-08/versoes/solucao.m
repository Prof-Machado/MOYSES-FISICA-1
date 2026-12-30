%% Problema 2.8 - O Sinal Amarelo

%% Dados
d1 = 45.0;       % distancia ate o cruzamento, m
a1 = 3.0;        % desaceleracao disponivel, m/s^2
tAmarelo = 3.0;  % duracao do sinal amarelo, s
a2 = 5.0;        % aceleracao do carro, m/s^2
d2 = 30.0;       % distancia do cruzamento, m

%% Calculo
vmin = (d1 - 0.5 * a1 * tAmarelo^2) / tAmarelo;
vmax = sqrt(2 * a2 * d2);

%% Resultado
fprintf('v minima = %.1f m/s = %.1f km/h\n', vmin, vmin * 3.6);
fprintf('v maxima = %.1f m/s = %.1f km/h\n', vmax, vmax * 3.6);
