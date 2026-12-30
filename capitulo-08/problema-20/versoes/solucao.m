%% Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 8.20 · A Inércia Da Energia

%% Dados
M = 1000.0; L = 10.0; m = 0.01; v = 400.0;

%% Cálculo
V = -m * v / M;
DX = V * L / v;
dx = m * L / M;

%% Resultado
fprintf('V = %.2e m/s; dX = %.2e m; dx = %.2e m; soma = %.1e\n', V, DX, dx, DX + dx);
fprintf('(e) DX = -E*L/(M*c^2)    (f) E = m*c^2\n');
