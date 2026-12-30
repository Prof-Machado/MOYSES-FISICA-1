%% Problema 2.15 - O Vaso que Cai do Edificio

%% Dados
g = 9.8;    % m/s^2

%% Velocidade no 3o andar (janela de 20 m em 0,5 s)
v1 = (20 - 0.5 * g * 0.5^2) / 0.5;

%% (a) altura do edificio
H = 20 + v1^2 / (2 * g);

%% (b) velocidade ao atingir o solo
v = v1 + g * 0.5;

%% Resultado
fprintf('v no 3 andar = %.2f m/s\n', v1);
fprintf('(a) H = %.1f m\n', H);
fprintf('(b) v = %.1f m/s = %.0f km/h\n', v, v * 3.6);
