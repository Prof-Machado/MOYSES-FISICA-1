% Moysés Nussenzveig, Física Básica 1 (4a ed.) - Problema 7.7
% Trabalho num Quadrado

%% Dados
vertices = [0 0; 1 0; 1 1; 0 1; 0 0];
n = 4000;
F1 = @(x, y) deal(10*y, -10*x);
F2 = @(x, y) deal(10*y, 10*x);

%% Cálculo
W1 = trabalhoNoCaminho(F1, vertices, n);
W2 = trabalhoNoCaminho(F2, vertices, n);

%% Resultado
fprintf('W1 (F1 = 10y i - 10x j) = %.4f J -> não conservativa\n', W1);
fprintf('W2 (F2 = 10y i + 10x j) = %.4f J -> conservativa, U = -10xy\n', W2);

%% Funções locais
function W = trabalhoNoCaminho(F, vertices, n)
    W = 0;
    for k = 1:size(vertices, 1) - 1
        p0 = vertices(k, :); p1 = vertices(k + 1, :);
        t = ((0:n-1) + 0.5) / n;
        x = p0(1) + (p1(1) - p0(1)) * t;
        y = p0(2) + (p1(2) - p0(2)) * t;
        [Fx, Fy] = F(x, y);
        W = W + sum(Fx * (p1(1) - p0(1)) + Fy * (p1(2) - p0(2))) / n;
    end
end
