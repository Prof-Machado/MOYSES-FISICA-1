%% Problema 10.14 - Esfera com Cavidade

%% Dados (unidades com rho*G = 1): esfera cheia R menos esfera -a em (d,0)
R = 1.0; a = 0.35; d = 0.45;
k = 4/3 * pi;

%% Cálculo: campo de uma esfera uniforme (centro c, raio rr, sinal s)
g = @(p, c, s, rr) campo_esfera(p, c, s, rr, k);

%% Amostragem de pontos dentro da cavidade (deve dar sempre (-k*d, 0))
ts = linspace(0, 6, 7);
amostra = zeros(numel(ts), 2);
for i = 1:numel(ts)
    p = [d + 0.2*cos(ts(i)), 0.2*sin(ts(i))];
    campo = g(p, [0 0], 1, R) + g(p, [d 0], -1, a);
    amostra(i, :) = campo;
end

%% Resultado
fprintf('campo esperado na cavidade: (%.4f, 0)\n', -k*d);
disp('primeiros 3 pontos amostrados:');
disp(amostra(1:3, :));

function out = campo_esfera(p, c, s, rr, k)
    v = p - c;
    n = norm(v);
    if n <= rr
        out = -s * k * v;
    else
        out = -s * k * v * rr^3 / n^3;
    end
end
