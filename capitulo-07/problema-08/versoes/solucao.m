% Moysés Nussenzveig, Física Básica 1 (4a ed.) - Problema 7.8
% Potencial no Semiespaço

%% Dados
F0 = 2.0; k = 3.0;
U = @(x, y, z) F0*z + 0.5*k*(x.^2 + y.^2);
p = [0.4, -0.7, 1.2];
h = 1e-6;

%% Cálculo (gradiente numérico central)
grad = zeros(1, 3);
for i = 1:3
    dp = zeros(1, 3); dp(i) = h;
    grad(i) = (U(p(1)+dp(1), p(2)+dp(2), p(3)+dp(3)) - U(p(1)-dp(1), p(2)-dp(2), p(3)-dp(3))) / (2*h);
end
esperado = [-k*p(1), -k*p(2), -F0];

%% Resultado
fprintf('-grad U = [%.6f, %.6f, %.6f]\n', -grad);
fprintf('esperado  [%.6f, %.6f, %.6f]\n', esperado);
fprintf('(a) F = (-kx, -ky, -F0)   (b) constante ao longo de Oz\n');
fprintf('(c) elástica no plano xy   (d) z = C/F0 - k/(2F0)*(x^2+y^2): paraboloides\n');
