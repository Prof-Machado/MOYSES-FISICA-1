%% Problema 12.22 - Até Onde Sobe O Homem Na Escada

%% Dados
M = 15.0;
m = 75.0;
l = 4.0;
mu = 0.4;
theta = deg2rad(25);

%% Cálculo
d = M/m * l * (mu/tan(theta) * (1 + m/M) - 0.5);
f = (M*l/2 + m*d) * tan(theta) / l;

%% Resultado
fprintf('d = %.3f m\n', d);
fprintf('atrito necessario = %.3f (= mu*(M+m) = %.3f, em unidades de g)\n', f, mu*(M+m));
