%% Problema 5.2 -- Onde a Lua Equilibra a Terra
% Moyses Nussenzveig, Fisica Basica 1 (4a ed.)

%% Dados
rho_L = 3.34; rho_T = 5.52;   % densidades (g/cm^3)
R_L = 1738; R_T = 6371;       % raios (km)

%% Calculo
% M = (4/3) pi rho R^3  =>  ML/MT = (rhoL/rhoT)(RL/RT)^3
razao_M = (rho_L / rho_T) * (R_L / R_T)^3;

% Ponto de equilibrio gravitacional: G*MT/x^2 = G*ML/(D-x)^2
% => x/D = 1 / (1 + sqrt(ML/MT))
frac_x = 1 / (1 + sqrt(razao_M));

%% Resultado
fprintf('ML/MT = %.5f\n', razao_M);
fprintf('x/D = %.4f\n', frac_x);
