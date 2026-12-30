%% Dados
g = 9.8; d = 30.0; h = 15.0;
v0_list = [40, 30, 22];

%% Cálculo
theta = atan2(h, d);
distancia = hypot(d, h);

%% Resultado
for v0 = v0_list
    ts = distancia / v0;
    y = h - g*ts^2/2;
    fprintf('v0 = %d m/s: t* = %.3f s, y_bala = y_macaco = %.2f m\n', v0, ts, y);
end
