% Moysés Nussenzveig, Física Básica 1 (4a ed.) - Problema 7.4
% Diagonais do Cubo

%% Dados
d1 = [1, 1, 1];
d2 = [1, 1, -1];

%% Cálculo
c = dot(d1, d2) / (norm(d1) * norm(d2));
angulo = rad2deg(acos(c));

%% Resultado
fprintf('cos(phi) = %.4f\n', c);
fprintf('ângulo entre as diagonais = %.2f graus\n', angulo);
