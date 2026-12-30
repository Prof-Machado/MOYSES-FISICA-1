%% Problema 3.28 -- Dois Navios Em Ilheus

%% Dados: posicao relativa projetada nos eixos a 45 graus
c = cos(pi/4);
r = @(t) hypot(c*(28*t - 40), c*(4*t + 40));

%% Calculo: distancia minima no intervalo t em [0, 3] h
[t_min, d_min] = fminbnd(r, 0, 3);
hora = 8 + floor(t_min);
minuto = round(60*mod(t_min, 1));

%% Resultado
fprintf('t = %.3f h -> %d h %d min\n', t_min, hora, minuto);
fprintf('d min = %.2f milhas = %.1f km\n', d_min, d_min*1.852);
