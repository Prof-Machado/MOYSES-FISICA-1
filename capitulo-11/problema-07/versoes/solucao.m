%% Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 11.7 · Órbitas Pelo Potencial Efetivo

%% Dados
GMm = 1.0;
l2m = 1.0;   % GMm = 1, l^2/m = 1 (m = 1)
E   = -0.3;

%% Cálculo
% V_ef(r) = E  =>  E*r^2 + GMm*r - l2m/2 = 0
raizes = roots([E, GMm, -l2m/2]);
raizes = sort(real(raizes));
rp = raizes(1);
ra = raizes(2);
a  = (rp + ra) / 2;
ecc = sqrt(1 + l2m / (2 * a^2 * E));

%% Resultado
fprintf('r0 = 1, E0 = -0,5; E = %.1f: rp = %.4f, ra = %.4f, a = %.4f (-GMm/2E = %.4f); e = %.4f = (ra-rp)/(ra+rp) = %.4f\n', ...
    E, rp, ra, a, -GMm/(2*E), ecc, (ra-rp)/(ra+rp));
