%% Problema 13.2 - Bloco e mola no carrinho acelerado

%% Dados
m = 1.0; k = 25.0; A = 2.5;

%% Calculo
x0 = m*A/k;
w = sqrt(k/m);
T = 2*pi/w;
xmax = 2*x0;

%% Resultado
fprintf('x0 = %.3f m\n', x0);
fprintf('T = %.3f s\n', T);
fprintf('xmax = %.3f m\n', xmax);
