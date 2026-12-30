%% Problema 12.23 - A Pilha De Blocos

%% Dados
l = 1.0;
N = 6;

%% Cálculo
k = 1:(N-1);
over = l ./ (2*k);                     % avanço do bloco k (do topo) sobre o de baixo
x = zeros(1, N);                       % borda direita de cada bloco (x(1) = o de baixo)
for i = 2:N
    x(i) = x(i-1) + over(N - i + 1);
end
d = x(end) - x(1);
d_formula = (l/2) * sum(1 ./ (1:(N-1)));

%% Resultado
fprintf('N = %d: d = %.4f l (formula: (l/2) H_%d = %.4f l)\n', N, d, N-1, d_formula);
