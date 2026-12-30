%% Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 12.2
%% Placa Retangular e Disco

%% Dados
a = 2.0; b = 1.0; R = 1.0; n = 1201;

%% (a) placa retangular, eixo perpendicular pelo centro
x = linspace(-a/2, a/2, n);
y = linspace(-b/2, b/2, n);
[X, Y] = meshgrid(x, y);
I_placa = mean(X(:).^2 + Y(:).^2);
I_teorico_placa = (a^2 + b^2) / 12;

%% (b) disco, eixo diametral
x = linspace(-R, R, n);
y = linspace(-R, R, n);
[X, Y] = meshgrid(x, y);
dentro = X.^2 + Y.^2 <= R^2;
I_disco = mean(Y(dentro).^2);
I_teorico_disco = R^2 / 4;

%% Resultado
fprintf('(a) placa: I/M = %.4f; (a^2+b^2)/12 = %.4f\n', I_placa, I_teorico_placa);
fprintf('(b) disco: I_diam/M = %.4f; R^2/4 = %.4f\n', I_disco, I_teorico_disco);
