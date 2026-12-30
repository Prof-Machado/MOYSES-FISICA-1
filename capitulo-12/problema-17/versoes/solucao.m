%% Problema 12.17 - A Bola De Boliche

%% Dados
v0 = 8.0;
mu = 0.1;
g = 9.8;

%% Cálculo
t1 = 2*v0 / (7*mu*g);
v1 = 5*v0/7;
d = v0*t1 - 0.5*mu*g*t1^2;
d_check = 12/49 * v0^2/(mu*g);

%% Resultado
fprintf('t = %.3f s\n', t1);
fprintf('v = %.3f m/s\n', v1);
fprintf('d = %.3f m (= 12/49 v0^2/(mu g) = %.3f)\n', d, d_check);
