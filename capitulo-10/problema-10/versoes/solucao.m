%% Problema 10.10 - Duas Massas que se Atraem

%% Dados
G = 1.0; m1 = 2.0; m2 = 5.0; r0 = 10.0;
x1 = 0.0; x2 = r0; v1 = 0.0; v2 = 0.0; dt = 1e-5;

%% Integração numérica (Euler) até separação r = 4
while x2 - x1 > 4.0
    a = G / (x2 - x1)^2;
    v1 = v1 + m2 * a * dt;
    v2 = v2 - m1 * a * dt;
    x1 = x1 + v1 * dt;
    x2 = x2 + v2 * dt;
end
r = x2 - x1;
k = sqrt(2 * G / (m1 + m2) * (1 / r - 1 / r0));

%% Resultado
fprintf('r = %.4f: v1 = %.4f (fórmula %.4f); v2 = %.4f (fórmula %.4f)\n', ...
        r, v1, m2*k, -v2, m1*k);
