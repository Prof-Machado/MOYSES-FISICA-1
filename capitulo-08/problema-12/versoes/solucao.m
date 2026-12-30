%% Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 8.12 · CM do Disco Furado

%% Dados
A1 = 1.0;
A2 = 0.25;
y2 = 0.25;

%% Cálculo
y = -A2 * y2 / (A1 - A2);

%% Resultado
fprintf('y_CM = %.5f m = -1/12 = %.5f\n', y, -1/12);
