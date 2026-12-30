%% Problema 7.15 - O Vagão no Plano Inclinado

%% Dados
g = 9.8;
m1 = 4000.0; m2 = 500.0;
mu = 0.5;
v1 = 4.5/3.6;
a = deg2rad(45);

%% Cálculo
F = m1*g*sin(a) - mu*m1*g*cos(a) - 2*m2*g;
K = 0.5*m1*v1^2 + 0.5*m2*(2*v1)^2;
s1 = K/F;

%% Resultado
fprintf('força líquida por metro = %.1f N; energia cinética = %.1f J; s1 = %.3f m\n', F, K, s1);
