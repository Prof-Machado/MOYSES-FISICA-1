%% Problema 7.13 - O Satélite Síncrono

%% Dados
G = 6.674e-11;
M = 5.972e24;
R = 6.371e6;
T = 24*3600;

%% Cálculo
r  = (G*M*T^2/(4*pi^2))^(1/3);
v  = sqrt(2*G*M*(1/R - 1/r));
vo = sqrt(2*G*M*(1/R - 1/(2*r)));

%% Resultado
fprintf('(a) r = %.0f km = %.2f R_T\n', r/1e3, r/R);
fprintf('(b) v = %.2f km/s (com velocidade orbital: %.2f km/s)\n', v/1e3, vo/1e3);
