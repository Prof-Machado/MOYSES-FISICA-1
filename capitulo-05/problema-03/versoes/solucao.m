%% Problema 5.3 -- Atomo de Hidrogenio
% Moyses Nussenzveig, Fisica Basica 1 (4a ed.)

%% Dados
k = 8.988e9; e = 1.602e-19;   % constante de Coulomb e carga elementar
G = 6.674e-11;                % constante gravitacional
me = 9.109e-31; mp = 1.673e-27; % massas do eletron e do proton
r_Bohr = 0.5e-10;             % raio de Bohr (m)
d_Terra_Lua = 3.84e8;         % distancia Terra-Lua (m)

%% Calculo
razao_FC_FG = k * e^2 / (G * me * mp);
r_linha = r_Bohr * sqrt(razao_FC_FG);
em_terras_lua = r_linha / d_Terra_Lua;

%% Resultado
fprintf('FC/FG = %.3e\n', razao_FC_FG);
fprintf('r'' = %.3e m\n', r_linha);
fprintf('r'' / d(Terra-Lua) = %.1f\n', em_terras_lua);
