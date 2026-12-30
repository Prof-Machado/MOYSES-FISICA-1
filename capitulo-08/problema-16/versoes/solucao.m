%% Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 8.16 · Erguendo A Corrente

%% Dados
lam = 0.5;
L = 1.5;
v = 0.5;
g = 9.8;

%% Cálculo
y = linspace(0, L, 200);
F = lam * g * y + lam * v^2;
W = trapz(y, F);

%% Resultado
fprintf('F0 = %.3f N; FL = %.3f N; razão = %.1f; W = %.3f J\n', ...
    F(1), F(end), F(end) / F(1), W);
