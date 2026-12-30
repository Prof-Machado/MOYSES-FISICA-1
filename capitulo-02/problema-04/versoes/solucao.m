%% Problema 2.4 - Decolagem do Jato

%% Dados
v = 500 / 3.6;      % m/s
a = 4.0;             % m/s^2

%% Calculo
t = v / a;
d = v^2 / (2 * a);

%% Resultado
fprintf('t = %.1f s\n', t);
fprintf('d = %.0f m\n', d);
