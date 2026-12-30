%% Problema 2.16 - O Foguete Meteorologico

%% Dados
g = 9.8;       % m/s^2
a = 1.5 * g;   % aceleracao durante a queima
tq = 30.0;     % s, tempo de queima

%% Fim da queima
v1 = a * tq;
h1 = a * tq^2 / 2;

%% (a) altitude maxima (apos desligar o motor, subida livre)
H = h1 + v1^2 / (2 * g);

%% (b) velocidade no solo e tempo total ate o impacto
v = sqrt(2 * g * H);
t = tq + v1 / g + sqrt(2 * H / g);

%% Resultado
fprintf('fim da queima: v1 = %.0f m/s, h1 = %.0f m\n', v1, h1);
fprintf('(a) h max = %.0f m\n', H);
fprintf('(b) v = %.0f m/s = %.0f km/h, t = %.0f s\n', v, v * 3.6, t);
