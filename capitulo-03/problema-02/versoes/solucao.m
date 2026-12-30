%% Dados
d = [-1290.0, 1630.0];

%% Cálculo
D = hypot(d(1), d(2));
ang = atan2d(1290, 1630);
vb = 1630 / (2 + 10/60);
vc = d / 4;
vm = D / 4;

%% Resultado
fprintf('(a) |d| = %.0f km, %.1f graus a oeste do norte\n', D, ang);
fprintf('(b) v = %.0f km/h para o norte\n', vb);
fprintf('(c) v = (%.1f, %.1f) km/h, |v| = %.0f km/h\n', vc(1), vc(2), vm);
