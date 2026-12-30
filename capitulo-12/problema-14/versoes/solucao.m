%% Problema 12.14 - A Roda Que Sobe A Rampa

%% Dados
g = 9.8;
R = 0.3;
v = 4.0;

%% Cálculo
% Conservação de energia: (3/4) M v^2 = M g (h - R)
h = R + 3*v^2/(4*g);

%% Resultado
fprintf('h = %.3f m (o centro sobe %.3f m)\n', h, h - R);
