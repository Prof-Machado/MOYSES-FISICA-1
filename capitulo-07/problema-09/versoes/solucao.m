% Moysés Nussenzveig, Física Básica 1 (4a ed.) - Problema 7.9
% Oscilador Isotrópico

%% Dados
k = 2.0;
r = [0.3, -1.1, 0.8];

%% Cálculo
F = -k * r;
FxR = cross(F, r);

%% Resultado
fprintf('F = [%.4f, %.4f, %.4f]\n', F);
fprintf('F x r = [%.4f, %.4f, %.4f] (paralela a r)\n', FxR);
fprintf('|F| = %.4f = k|r| = %.4f\n', norm(F), k*norm(r));
fprintf('F = -grad U = -k r: força central, |F| = kr (Hooke)\n');
