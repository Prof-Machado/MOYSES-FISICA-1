%% Problema 7.18 - Bolinha no Círculo Vertical

%% Dados
g = 9.8; l = 1.0;

%% Cálculo
vB = sqrt(5*g*l);
m = 4.41/(3*g);
TB = m*g + m*vB^2/l;
TA = m*(vB^2 - 2*g*l)/l;

%% Resultado
fprintf('vB = %.2f m/s; m = %.3f kg; TB - TA = %.2f N\n', vB, m, TB - TA);
