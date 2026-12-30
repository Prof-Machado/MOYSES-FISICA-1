% Moysés Nussenzveig, Física Básica 1 (4a ed.) - Problema 7.3
% Soma e Diferença de Mesmo Módulo

%% Dados
a = [2.0, 1.0];
b = [-1.0, 2.0];

%% Cálculo
norma_soma = norm(a + b);
norma_dif = norm(a - b);
produto = dot(a, b);

%% Resultado
fprintf('|a+b| = %.4f\n', norma_soma);
fprintf('|a-b| = %.4f\n', norma_dif);
fprintf('a . b = %.4f\n', produto);
fprintf('|a+b|^2 - |a-b|^2 = 4(a.b) = 0 => ângulo entre a e b = 90 graus\n');
