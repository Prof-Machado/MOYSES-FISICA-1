%% Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 11.11 · O momento angular da roda

%% Dados
M = 20.0; R = 50.0; v = 20.0; I = 1.2; a = 0.3;

%% Cálculo
Lint = I*v/a;
Lorb = M*v*R;
Ltotal = hypot(Lint, Lorb);
theta = atand(I/(M*R*a));

%% Resultado
fprintf('interno = %.1f; orbital = %.0f; total = %.1f; theta = %.3f graus\n', ...
    Lint, Lorb, Ltotal, theta);
