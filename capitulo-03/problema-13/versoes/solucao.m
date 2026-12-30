%% Dados
g = 9.8; v0 = 15.0; D = 9.0; H = 2.4;

%% Cálculo
Am = v0^2/g;
k = D^2/(2*Am);
th = atan(sort(roots([k, -D, H + k])));
R = Am*sin(2*th);

%% Resultado
fprintf('A_m = %.2f m; angulos rente a trave = %s graus; alcances = %s m\n', ...
    Am, mat2str(round(rad2deg(th), 1)), mat2str(round(R, 2)));
fprintf('(a) apanhador agachado a no maximo %.2f m atras da trave\n', min(R) - D);
fprintf('(b) espectadores a mais de %.1f m do penalti (%.1f m atras do gol)\n', Am, Am - D);
