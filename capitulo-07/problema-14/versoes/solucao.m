%% Problema 7.14 - Trabalhos Virtuais

%% Dados
g = 9.8;
m1 = 3.0; l1 = 0.4; l2 = 0.6;
d = 1e-3;

%% Item (a) - braços l1, l2
m2a = m1*l1/l2;
dWa = (-m1*l1 + m2a*l2)*g*d;

%% Item (b) - ângulos 30 e 60 graus
t1 = deg2rad(30);
t2 = deg2rad(60);
m2b = m1*sin(t1)/sin(t2);
dWb = (m2b*sin(t2) - m1*sin(t1))*g*d;

%% Resultado
fprintf('(a) m2 = %.4f: dW = %.2e\n', m2a, dWa);
fprintf('(b) m2 = %.4f: dW = %.2e\n', m2b, dWb);
