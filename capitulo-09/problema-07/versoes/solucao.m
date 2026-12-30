%% Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 9.7 · O Pêndulo De Newton

%% Dados
v = 1.0;

%% Cálculo e Resultado
% Para n' bolas saírem com velocidade comum v', a conservação de momento
% e de energia cinética (nv = n'v', nv^2 = n'v'^2) só admite a solução trivial.
for n = 1:3
    for n2 = 1:4
        v2 = n * v / n2;
        if abs(n2 * v2^2 - n * v^2) < 1e-12
            fprintf('n = %d: só n'' = %d com v'' = %g\n', n, n2, v2);
        end
    end
end
fprintf('(a) nv = n''v'', nv^2 = n''v''^2  =>  v'' = v, n'' = n\n');
fprintf('(b) v1 + v2 = 2v, v1^2 + v2^2 = 2v^2  =>  v1 = v2 = v\n');
