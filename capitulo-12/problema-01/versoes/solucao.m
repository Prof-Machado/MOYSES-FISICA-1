%% Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 12.1
%% Teorema dos Eixos Perpendiculares

%% Amostragem da placa irregular
rng(5);
n = 200000;
pts = -1 + 2 * rand(n, 2);
dentro = (pts(:,1).^2 / 1 + pts(:,2).^2 / 0.3 < 1) | (pts(:,1) > 0.5);
pts = pts(dentro, :);
x = pts(:,1); y = pts(:,2);

%% Momentos de inércia por unidade de massa
dm = 1 / numel(x);
Ix = sum(y.^2) * dm;
Iy = sum(x.^2) * dm;
Iz = sum(x.^2 + y.^2) * dm;

%% Resultado
fprintf('placa irregular: Ix = %.5f, Iy = %.5f, Ix + Iy = %.5f, Iz = %.5f\n', Ix, Iy, Ix + Iy, Iz);
fprintf('Iz = Ix + Iy (teorema dos eixos perpendiculares)\n');
