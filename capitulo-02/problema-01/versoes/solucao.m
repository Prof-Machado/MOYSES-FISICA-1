%% Problema 2.1 - A Lebre e a Tartaruga

%% Dados
vL = 30 / 3.6;      % m/s
vT = 1.5 / 60;      % m/s
D  = 600.0;         % m

%% Tempos de chegada
tT = D / vT;
tL = D / vL;
ts = tT - tL;       % duração máxima da soneca

h = floor(ts / 3600);
r = mod(ts, 3600);
m = floor(r / 60);
s = mod(r, 60);

%% Resultado
fprintf('t_T = %.0f s, t_L = %.0f s\n', tT, tL);
fprintf('soneca maxima = %.0f s = %.0f h %.0f min %.0f s\n', ts, h, m, s);
