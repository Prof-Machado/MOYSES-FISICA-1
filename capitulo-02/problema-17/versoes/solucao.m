%% Problema 2.17 - Grafico V x T da Fig. 2.19

%% Dados (pontos do grafico v(t))
tp = [0, 8, 12, 16];
vp = [0, 12, -12, -12];

%% Interpolacao, derivada e integral
t = linspace(0, 16, 3201);
v = interp1(tp, vp, t, 'linear');
a = gradient(v, t);
dx = (v(2:end) + v(1:end-1)) / 2 .* diff(t);
x = [0, cumsum(dx)];

k = find(t >= 12, 1);
espaco_percorrido = sum(abs(dx(1:k-1)));

%% Resultado
fprintf('(b) percorrido ate 12 s = %.1f m\n', espaco_percorrido);
fprintf('(c) x(12) = %.1f m\n', x(k));
