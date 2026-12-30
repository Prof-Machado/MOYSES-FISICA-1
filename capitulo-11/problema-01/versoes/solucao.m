%% Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 11.1 · Área Orientada

%% Dados
a = [ 2.04091912, -2.55566503,  0.41809885];
b = [-0.56776961, -0.45264929, -0.21559716];
c = [-2.01998613, -0.23193238, -0.86521308];

%% Áreas orientadas das quatro faces do tetraedro
S1 = -cross(a, b) / 2;
S2 = -cross(b, c) / 2;
S3 = -cross(c, a) / 2;
S4 =  cross(b - a, c - a) / 2;

soma = S1 + S2 + S3 + S4;

%% Verificação de orientação (normais apontando para fora)
centro = (a + b + c) / 4;
faces  = {zeros(1,3), a, b; zeros(1,3), b, c; zeros(1,3), c, a; a, b, c};
normais = {S1, S2, S3, S4};
externas = true;
for k = 1:4
    centroide_face = sum(reshape([faces{k,:}], 3, 3), 1) / 3;
    if dot(normais{k}, centroide_face - centro) <= 0
        externas = false;
    end
end

%% Resultado
fprintf('soma = [%.3g %.3g %.3g]; todas externas: %d\n', soma(1), soma(2), soma(3), externas);
fprintf('(a) a x b = área orientada do paralelogramo\n');
fprintf('(b) S1 + S2 + S3 + S4 = 0\n');
