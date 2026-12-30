%% Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 9.3 · Colisão Elástica Vista Do CM

%% Dados
m1 = 2.0; m2 = 5.0;
v1 = 3.0; v2 = -1.0;

%% Cálculo
M = m1 + m2;
V = (m1 * v1 + m2 * v2) / M;
v1f = ((m1 - m2) * v1 + 2 * m2 * v2) / M;
v2f = (2 * m1 * v1 + (m2 - m1) * v2) / M;
vri = v2 - v1;

v1i_cm = v1 - V;
v1f_cm = v1f - V;
v2i_cm = v2 - V;
v2f_cm = v2f - V;
Vdepois = (m1 * v1f + m2 * v2f) / M;

%% Resultado
fprintf('V antes = %.4f, depois = %.4f\n', V, Vdepois);
fprintf('v1i'' = %.4f = %.4f; v1f'' = %.4f; v2i'' = %.4f; v2f'' = %.4f\n', ...
    v1i_cm, -m2 / M * vri, v1f_cm, v2i_cm, v2f_cm);
fprintf('(b) v1i'' = -(m2/M) vri,  v2i'' = (m1/M) vri\n');
fprintf('(c) v1f'' = -v1i'',  v2f'' = -v2i'',  vrf = -vri\n');
