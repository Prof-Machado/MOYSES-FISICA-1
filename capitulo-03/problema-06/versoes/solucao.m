%% Dados
d = [100.0, -100.0, 100.0];

%% Cálculo
modulo = norm(d);
elevacao = atan2d(d(3), hypot(d(1), d(2)));

%% Resultado
fprintf('(a) |d| = %.1f m\n', modulo);
fprintf('(b) elevacao = %.1f graus\n', elevacao);
fprintf('(c) projecao (100, -100): sudeste\n');
