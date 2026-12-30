%% Problema 2.5 - Graficos do Velocimetro

%% Dados (velocimetro por trechos)
tp = [0, 0.5, 2, 2.5, 3, 3.5, 4.5, 5];   % min
vp = [0, 45, 45, 0, 0, 75, 75, 0];       % km/h

%% Interpolacao
t = linspace(0, 5, 2001);
v = interp1(tp, vp, t, 'linear');
a = gradient(v / 3.6, t * 60);           % m/s^2
x = [0, cumsum((v(2:end) + v(1:end-1)) / 2 .* diff(t) / 60)];  % km

%% Aceleracao media em janelas
media = @(t1, t2) (interp1(tp, vp, t2) - interp1(tp, vp, t1)) / 3.6 / ((t2 - t1) * 60);

%% Resultado
fprintf('a media 0-1 min = %+.3f m/s^2\n', media(0, 1));
fprintf('a media 2-3 min = %+.3f m/s^2\n', media(2, 3));
fprintf('espaco total = %.3f km\n', x(end));
