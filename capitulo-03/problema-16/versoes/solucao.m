%% Problema 3.16 -- O Canhao e a Montanha

%% Dados
g = 9.8;
R = 1000.0;
h = 400.0;
d = 100.0;

%% Calculo
t1 = sqrt(2*h/g);
vx = R/t1;
t2 = sqrt(2*(h+d)/g);
OP_simulacao = vx*(t1+t2);
OP_formula = R*(1 + sqrt(1 + d/h));

%% Resultado
fprintf('R = %.1f m, h = %.1f m, d = %.1f m\n', R, h, d);
fprintf('OP (simulacao) = %.2f m\n', OP_simulacao);
fprintf('OP (formula)   = %.2f m\n', OP_formula);
