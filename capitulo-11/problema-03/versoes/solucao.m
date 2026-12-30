%% Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 11.3 · Momento Angular De Duas Partículas

%% Dados
m1 = 2.0; m2 = 7.0;
r1 = [ 0.18905338, -0.52274844, -0.41306354];
r2 = [-2.44146738,  1.79970738,  1.14416587];
v1 = [-0.32542284,  0.77380659,  0.28121067];
v2 = [-0.55382284,  0.97756745, -0.31055655];

%% Momento angular total em relação ao centro de massa
M = m1 + m2;
R = (m1 * r1 + m2 * r2) / M;
V = (m1 * v1 + m2 * v2) / M;
L = m1 * cross(r1 - R, v1 - V) + m2 * cross(r2 - R, v2 - V);

%% Momento angular relativo: L_CM = mu * (r x v), mu = m1 m2 / (m1 + m2)
mu = m1 * m2 / M;
L_rel = mu * cross(r2 - r1, v2 - v1);

%% Resultado
fprintf('L = [%.6f %.6f %.6f]\n', L(1), L(2), L(3));
fprintf('mu r x v = [%.6f %.6f %.6f]\n', L_rel(1), L_rel(2), L_rel(3));
