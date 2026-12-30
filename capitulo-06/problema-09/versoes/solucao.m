%% Problema 6.9 - Duas Laminas e uma Mola

%% Dados (exemplo numerico)
m = 0.1;
g = 9.8;
k = 50.0;

%% Calculo
compressao = m * g / k;
x = 2 * m * g / k;
alongamento = x - compressao;
forca = k * alongamento;

%% Resultado
fprintf('compressao = %.4f m\n', compressao);
fprintf('x_min = %.4f m\n', x);
fprintf('alongamento no topo = %.4f m -> forca %.3f N = mg = %.3f N\n', alongamento, forca, m * g);
