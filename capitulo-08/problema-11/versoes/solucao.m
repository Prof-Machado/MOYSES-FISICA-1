%% Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 8.11 · CM da placa OABCD

%% Dados
O = [0, 0]; A = [1, 0]; B = [1, 1]; C = [0.5, 0.5]; D = [0, 1];

%% Cálculo (a) — média dos CMs dos 3 triângulos
tri = {[O; A; C], [A; B; C], [O; C; D]};
ra = [0, 0];
for k = 1:numel(tri)
    t = tri{k};
    ra = ra + sum(t, 1) / 3;
end
ra = ra / 3;

%% Cálculo (b) — placa cheia menos o triângulo removido
rCheio = [0.5, 0.5];
rBCD = sum([B; C; D], 1) / 3;
rb = (1 * rCheio - 0.25 * rBCD) / 0.75;

%% Resultado
fprintf('(a) CM = (%.4f, %.4f)\n', ra(1), ra(2));
fprintf('(b) CM = (%.4f, %.4f)\n', rb(1), rb(2));
fprintf('7/18 = %.4f\n', 7/18);
