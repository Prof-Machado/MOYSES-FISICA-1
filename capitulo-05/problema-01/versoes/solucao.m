%% Problema 5.1 -- O Pulo na Lua
% Moyses Nussenzveig, Fisica Basica 1 (4a ed.)

%% Dados
rho_L = 3.34; R_L = 1738;   % densidade (g/cm^3) e raio (km) da Lua
rho_T = 5.52; R_T = 6371;   % densidade e raio da Terra
h_Terra = 0.60;             % altura do pulo na Terra (m)

%% Calculo
% g = (4/3) pi G rho R  =>  g_L/g_T = (rho_L R_L)/(rho_T R_T)
razao_g = (rho_L * R_L) / (rho_T * R_T);
h_Lua = h_Terra / razao_g;

%% Resultado
fprintf('gL/gT = %.4f\n', razao_g);
fprintf('h_Lua = %.2f m\n', h_Lua);
