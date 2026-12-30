%% Problema 3.29 -- Dois Trens Na Estacao

%% Item (a): velocidade relativa do trem 2 em relacao ao trem 1
v21 = [-60, 60];
modulo_v21 = norm(v21);

%% Item (c): distancia minima -- trajetoria relativa r(t) = (2 - t, t)
% d(t)^2 = (2-t)^2 + t^2 = 2t^2 - 4t + 4, minimo em t = 1 min
t_min = 1;
d_min = hypot(2 - t_min, t_min);

%% Resultado
fprintf('(a) v21 = (%.0f, %.0f) km/h, |v21| = %.1f km/h\n', v21(1), v21(2), modulo_v21);
fprintf('(c) d min = %.3f km em t = %.2f min\n', d_min, t_min);
