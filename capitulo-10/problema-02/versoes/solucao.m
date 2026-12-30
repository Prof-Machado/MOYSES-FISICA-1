%% Problema 10.2 - Órbita Rasante e Densidade

%% Dados
G = 6.67e-11;       % constante gravitacional, N m^2/kg^2
rho = 5520.0;       % densidade média, kg/m^3
R = 6.37e6;         % raio do planeta, m

%% Cálculo
T = sqrt(3 * pi / (G * rho));
v = 2 * pi * R / T;

%% Resultado
fprintf('T = %.0f s = %.1f min; v = %.2f km/s\n', T, T/60, v/1e3);
