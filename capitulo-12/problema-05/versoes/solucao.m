%% Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 12.5
%% Cone em Torno do Eixo

%% Dados
R = 1.0; h = 2.0;

%% Integração numérica ao longo do eixo z
z = linspace(0, h, 200001);
rho = R * z / h;
dm = pi * rho.^2;

M = trapz(z, dm);
I = trapz(z, 0.5 * rho.^2 .* dm);

%% Resultado
fprintf('I/(M R^2) = %.5f; 3/10 = %.1f\n', I / (M * R^2), 0.3);
fprintf('I = integral de (1/2) rho^2 dm = (3/10) M R^2\n');
