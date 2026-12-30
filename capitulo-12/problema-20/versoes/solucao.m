%% Problema 12.20 - O Tambor E O Degrau

%% Dados
R = 1.0;
d = linspace(0.01, 0.9, 300);

%% Cálculo
F = sqrt(d .* (2*R - d)) ./ (R - d);

%% Resultado
d_meio = R/2;
F_meio = sqrt(d_meio*(2*R - d_meio)) / (R - d_meio);
fprintf('d = R/2: F/Mg = %.3f\n', F_meio);
