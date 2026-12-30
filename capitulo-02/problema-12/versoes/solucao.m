%% Problema 2.12 - Medindo g Com Dois Instantes

%% Dados (verificacao numerica com valores quaisquer)
g = 9.8;
v0 = 12.0;
z = 5.0;

%% Raizes de (g/2) t^2 - v0 t + z = 0
t = sort(roots([g / 2, -v0, z]));
t1 = t(1);
t2 = t(2);

%% Resultado
fprintf('t1 = %.4f s, t2 = %.4f s  ->  2z/(t1 t2) = %.4f = g\n', t1, t2, 2 * z / (t1 * t2));
