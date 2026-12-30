%% Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 11.5 · O Átomo De Bohr

%% Dados
k  = 8.99e9;
e  = 1.60e-19;
m  = 9.11e-31;
hb = 1.05e-34;
c  = 3.0e8;

%% Cálculo
r1 = hb^2 / (m * k * e^2);
E1 = -k * e^2 / (2 * r1) / e;
v1 = k * e^2 / hb;

%% Resultado
fprintf('r1 = %.3e m; E1 = %.2f eV; v1/c = %.3e = 1/%.0f\n', r1, E1, v1/c, c/v1);

fprintf('\nnível n | r_n (A) | E_n (eV)\n');
for n = 1:4
    fprintf('%7d | %7.2f | %8.2f\n', n, n^2 * r1 * 1e10, E1 / n^2);
end
