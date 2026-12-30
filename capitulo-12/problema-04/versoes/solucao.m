%% Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 12.4
%% Cubo em Torno de um Diâmetro (eixo que passa pelo centro, paralelo a uma aresta)

%% Amostragem do cubo (malha discreta de pontos)
n = 121;
g = linspace(-0.5, 0.5, n);
[X, Y, Z] = meshgrid(g, g, g);

%% Momento de inércia numérico em torno do eixo z (passando pelo centro)
I_numerico = mean(X(:).^2 + Y(:).^2);
I_teorico = 1 / 6;

%% Resultado
fprintf('I/(M a^2) numerico = %.5f; 1/6 = %.5f\n', I_numerico, I_teorico);
fprintf('I = (1/12)M(a^2 + a^2) = (1/6)Ma^2\n');
