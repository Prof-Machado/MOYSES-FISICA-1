%% Problema 2.9 - Ultrapassagem Segura

%% Dados
v = 80 / 3.6;    % m/s
a = 3.0;         % aceleracao, m/s^2
dRel = 30.0;     % avanco necessario sobre o carro ultrapassado, m

%% Calculo
t = sqrt(2 * dRel / a);
D = (v * t + dRel) + v * t;

%% Resultado
fprintf('t = %.2f s\n', t);
fprintf('D minima = %.1f m\n', D);
