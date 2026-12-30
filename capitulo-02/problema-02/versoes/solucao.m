%% Problema 2.2 - Carro De Corrida De 0 A 100 Km/H

%% Dados
v = 100 / 3.6;   % m/s
t = 4.0;         % s
g = 9.8;         % m/s^2

%% Aceleracao media e distancia percorrida
a = v / t;
d = v * t / 2;

%% Resultado
fprintf('a = %.2f m/s^2 = %.2f g\n', a, a / g);
fprintf('d = %.1f m\n', d);
