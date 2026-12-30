%% Problema 2.3 - Velocidade Media em Tres Trechos

%% Dados
d = [10, 10, 10];      % km
v = [40, 80, 30];       % km/h

%% Calculo
t = d ./ v;             % h
vm = sum(d) / sum(t);
media_aritmetica = mean(v);

%% Resultado
fprintf('tempos (h) = [%.3f %.3f %.3f], total = %.3f h\n', t(1), t(2), t(3), sum(t));
fprintf('velocidade media = %.1f km/h; media aritmetica = %.0f km/h\n', vm, media_aritmetica);
