%% Moyses Nussenzveig, Fisica Basica 1 (4a ed.) - Problema 9.19
%% Discos No Colchao De Ar (massas iguais, choque elastico com parametro de impacto b)

%% Caso particular: b = a (raio dos discos)
q = 0.5;                       % q = b / 2a
alfa = asin(q);
chi = pi - 2 * alfa;           % desvio no CM

theta1 = rad2deg(chi / 2);     % disco incidente
theta2 = rad2deg(alfa);        % disco atingido
v1 = 0.5;                      % v1 = v cos(theta1), com theta1 = 60 graus
v2 = sqrt(0.75);               % v2 = v cos(theta2), com theta2 = 30 graus

%% Resultado
fprintf('b = a: chi = %.1f graus\n', rad2deg(chi));
fprintf('theta1 = %.0f graus; theta2 = %.0f graus\n', theta1, theta2);
fprintf('v1 = %.3f v; v2 = %.3f v\n', v1, v2);
