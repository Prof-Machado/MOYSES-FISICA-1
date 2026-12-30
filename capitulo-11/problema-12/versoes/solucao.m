%% Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 11.12 · O pêndulo cônico puxado pelo orifício

%% Dados
g = 9.8; d1 = 0.5; t1 = deg2rad(30); t2 = deg2rad(60);

%% Cálculo
L1 = d1/sin(t1);
L2 = (L1^1.5 * (sin(t1)^2/sqrt(cos(t1))) / (sin(t2)^2/sqrt(cos(t2))))^(2/3);
w1 = sqrt(g/(L1*cos(t1)));
w2 = sqrt(g/(L2*cos(t2)));
d2 = L2*sin(t2);

%% Resultado
fprintf('L2 = %.4f m; puxado = %.3f m; omega2/omega1 = %.3f; v2/v1 = %.3f; l conservado: %.4f = %.4f\n', ...
    L2, L1-L2, w2/w1, w2*d2/(w1*d1), w1*d1^2, w2*d2^2);
