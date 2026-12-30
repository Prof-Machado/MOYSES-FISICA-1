%% Problema 6.7 - Forca Dada por um Grafico

%% Dados
xs = [0, 2, 4, 6, 7];
Fs = [-2, -2, 2, 2, 0];
x = linspace(0, 7, 701);
pontos = [2, 3, 4, 6, 7];

%% Interpolacao e trabalho acumulado
F = interp1(xs, Fs, x);
dx = diff(x);
Wseg = (F(1:end-1) + F(2:end)) / 2 .* dx;
W = [0, cumsum(Wseg)];
v = sqrt(9 + W);

%% Resultado
for xp = pontos
    i = round(xp * 100) + 1;
    fprintf('x = %d: W = %.2f J, v = %.3f m/s\n', xp, W(i), v(i));
end
