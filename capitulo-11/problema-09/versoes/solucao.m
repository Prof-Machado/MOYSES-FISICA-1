%% Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 11.9 · Espalhamento de Rutherford

%% Dados
kappa = 1.0; m = 1.0; v0 = 1.0;
b = linspace(0, 6, 300);

%% Cálculo
r0 = kappa/(m*v0^2) * (1 + sqrt(1 + (m*v0^2*b/kappa).^2));
idx = 101;  % equivalente a b(101) no MATLAB (1-based) == b[100] em Python
Vef = kappa./r0(idx) + m*v0^2*b(idx)^2./(2*r0(idx)^2);

%% Resultado
fprintf('b = %.2f: r0 = %.4f; V_ef(r0) = %.4f = mv0^2/2 = %.1f\n', ...
    b(idx), r0(idx), Vef, 0.5*m*v0^2);
