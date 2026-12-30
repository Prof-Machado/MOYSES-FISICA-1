%% Problema 2.10 - O Trem Entre Duas Estacoes

%% Dados (exemplo numerico)
a = 1.0;       % aceleracao, m/s^2
f = 2.0;       % frenagem, m/s^2
d = 1000.0;    % distancia entre estacoes, m

%% Perfil triangular (acelera ate o meio, freia ate parar)
V = sqrt(2 * d * a * f / (a + f));
T = V * (1 / a + 1 / f);

%% Resultado
fprintf('exemplo a=%.1f, f=%.1f, d=%.1f: t_min = %.1f s = sqrt(2d(a+f)/(af)) = %.1f s\n', ...
    a, f, d, T, sqrt(2 * d * (a + f) / (a * f)));
