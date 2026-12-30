%% Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 8.18 · A Gota Que Cresce

%% Dados
g = 9.8;
t = linspace(1e-3, 3, 30001);
n = length(t);

%% Cálculo
% Integração de Euler de dv/dt = -g - 3v/t, a partir de v(0) = 0
v = zeros(1, n);
for i = 1:n-1
    v(i+1) = v(i) + (-g - 3 * v(i) / t(i)) * (t(i+1) - t(i));
end

%% Resultado
fprintf('v(3 s) numérico = %.3f m/s; -g/4 * 3 = %.3f m/s\n', v(end), -g/4*3);
