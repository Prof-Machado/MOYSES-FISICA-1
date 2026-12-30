%% Problema 4.3 -- Cordas E Viga
% Moyses Nussenzveig, Fisica Basica 1 (4a ed.)

%% Dados
g = 9.8; P = 100 * g;

%% Calculo
TB = P / (cosd(30) - sind(30));
C = TB * cosd(30) / cosd(45);
soma = [-TB * cosd(30) + C * cosd(45), -P - TB * sind(30) + C * sind(45)];

%% Resultado
fprintf('T_A = %.0f N, T_B = %.0f N, C = %.0f N\n', P, TB, C);
fprintf('soma das forcas no no = [%.9f, %.9f]\n', soma(1), soma(2));
