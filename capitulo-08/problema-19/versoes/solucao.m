%% Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 8.19 · O Caminhão-Tanque

%% Dados
M = 8000.0; mu = 20.0; ve = 15.0; mc = 0.02; v0 = 10.0; g = 9.8;
t = linspace(0, 60, 600001);
n = length(t);
dt = t(2) - t(1);

%% Cálculo
% Integração de Euler de m dv/dt = mu*ve - mc*m*g, com mu = rho*lambda
v = zeros(1, n);
v(1) = v0;
for i = 1:n-1
    v(i+1) = v(i) + (mu * ve / (M - mu * t(i)) - mc * g) * dt;
end

%% Resultado
vFormula = v0 - mc*g*60 + ve*log(M / (M - mu*60));
fprintf('v(60 s) numérico = %.4f; fórmula = %.4f m/s\n', v(end), vFormula);
