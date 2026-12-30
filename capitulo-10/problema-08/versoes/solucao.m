%% Problema 10.8 - Três Massas num Triângulo

%% Dados
G = 1.0; m = 1.0; d = 1.0;
pts = d * [0 0; 1 0; 0.5 sqrt(3)/2];
cm = mean(pts, 1);

%% Cálculo
F = [0 0];
for k = 2:3
    q = pts(k, :);
    v = q - pts(1, :);
    F = F + G * m * m * v / norm(v)^3;
end
r = norm(pts(1, :) - cm);
omega = sqrt(norm(F) / (m * r));
u_cm = (cm - pts(1, :)) / r;
aponta_cm = norm(F/norm(F) - u_cm) < 1e-9;

%% Resultado
fprintf('|F| = %.4f (sqrt3 = %.4f); aponta para o CM: %d; omega = %.4f\n', ...
        norm(F), sqrt(3), aponta_cm, omega);
