%% Moysés Nussenzveig, Física Básica 1 (4ª ed.) — Problema 8.10
%% CM da Barra Dobrada

%% Dados (vértices da barra dobrada em três segmentos iguais, em metros)
pts = [0 0 0; 1 0 0; 1 1 0; 1 1 1];

%% Cálculo (centro de massa de cada segmento, depois média dos três)
pontosMedios = (pts(1:end-1, :) + pts(2:end, :)) / 2;
cm = mean(pontosMedios, 1);

%% Resultado
fprintf('CM = [%.4f, %.4f, %.4f] m\n', cm(1), cm(2), cm(3));
