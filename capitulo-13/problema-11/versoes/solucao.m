%% Problema 13.11 - Principio de Mach: estimativa de Gamma

%% Dados
G = 6.674e-11; c = 2.998e8; MU = 1e52; ly = 9.461e15;
RU = 2e10*ly;

%% Calculo
gamInt = 3/2;
gamma = gamInt*G*MU/(c^2*RU);

%% Resultado
fprintf('integral: %.4f (3/2); R_U = %.2e m; gamma = %.3f\n', gamInt, RU, gamma);
