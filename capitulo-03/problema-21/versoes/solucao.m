%% Problema 3.21 -- Quando Os Ponteiros Coincidem

%% Primeiro encontro apos as 9 h
t = 270/5.5;
minutos = floor(t);
segundos = 60*(t - minutos);
fprintf('9 h %d min %.1f s\n', minutos, segundos);

%% Tres ponteiros alinhados (segundo coincide com o minuto)
for k = 1:11
    tk = 43200*k/11;
    dif = mod(6*tk - 0.1*tk, 360);
    dif = min(dif, 360 - dif);
    fprintf('k=%2d: %6.3f h apos 12 h, ponteiro dos segundos a %6.1f graus do minuto\n', ...
        k, tk/3600, dif);
end
