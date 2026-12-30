%% Problema 5.10 -- Tres Massas e Tres Polias
% Moyses Nussenzveig, Fisica Basica 1 (4a ed.)

%% Dados
g = 9.8; m1 = 1.0; m2 = 3.0; m3 = 2.0;

%% Sistema linear
% Newton em cada massa (a positivo para cima) + vinculo do fio: a1+a2+2*a3=0
% [m1  0  0  -1] [a1]   [-m1 g]
% [ 0 m2  0  -1] [a2] = [-m2 g]
% [ 0  0 m3  -2] [a3]   [-m3 g]
% [ 1  1  2   0] [T ]   [  0  ]
A = [m1 0 0 -1;
     0 m2 0 -1;
     0 0 m3 -2;
     1 1 2 0];
b = [-m1*g; -m2*g; -m3*g; 0];

x = A \ b;
a1 = x(1); a2 = x(2); a3 = x(3); T = x(4);

%% Resultado
fprintf('a1 = %.2f m/s^2 (+ para cima)\n', a1);
fprintf('a2 = %.2f m/s^2 (+ para cima)\n', a2);
fprintf('a3 = %.2f m/s^2 (+ para cima)\n', a3);
fprintf('T  = %.2f N\n', T);
