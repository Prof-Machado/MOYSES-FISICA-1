%% Problema 2.18 - Derivada da Integral

%% Dados
f = @(u) 1 + 0.5 * u + 0.3 * sin(2 * u);
a = 0.5;
x = 2.5;

%% Verificacao numerica: [F(x+h) - F(x)]/h -> f(x) quando h -> 0
hs = [0.1, 0.01, 0.001];
for h = hs
    s = linspace(x, x + h, 201);
    razao = trapz(s, f(s)) / h;
    fprintf('h = %.3f: [F(x+h)-F(x)]/h = %.5f  (f(x) = %.5f)\n', h, razao, f(x));
end
