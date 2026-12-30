%% Dados
% Três pares (a, b) de exemplo, cada b escalado para |b| = |a|.
a_exemplos = {[1.2, -0.5], [-0.8, 1.5], [2.0, 0.3]};
b_exemplos = {[-0.3, 1.0], [1.5, 0.8], [-0.3, -2.0]};

%% Cálculo e Resultado
% (a+b)·(a-b) = |a|^2 - |b|^2 = 0 sempre que |a| = |b|, logo o ângulo é 90°.
for k = 1:numel(a_exemplos)
    a = a_exemplos{k};
    b = b_exemplos{k} * norm(a) / norm(b_exemplos{k});
    cosang = dot(a + b, a - b) / (norm(a + b) * norm(a - b));
    fprintf('angulo = %.4f graus\n', acosd(cosang));
end
