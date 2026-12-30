%% Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 11.10 · Força repulsiva em 1/r³

%% Dados
m = 1.0; A = 1.5; v0 = 2.0; b = 0.8;

%% Cálculo
r0 = sqrt(b^2 + A^2/v0^2);
Vef = m*v0^2/(2*r0^2) * (b^2 + A^2/v0^2);

%% Resultado
fprintf('r0 = %.4f; V_ef(r0) = %.4f = mv0^2/2 = %.4f\n', r0, Vef, 0.5*m*v0^2);
