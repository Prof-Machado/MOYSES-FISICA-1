%% Problema 5.5 -- Subida e Descida com Resistencia do Ar
% Moyses Nussenzveig, Fisica Basica 1 (4a ed.)
% Resistencia do ar proporcional a velocidade: a = -g - k*v

%% Dados
g = 9.8; k = 0.5; v0 = 20.0; dt = 1e-4;

%% Integracao numerica (Euler explicito)
t = 0.0; y = 0.0; v = v0;
t_subida = NaN; h_max = NaN;
while true
    v = v + (-g - k * v) * dt;
    y = y + v * dt;
    t = t + dt;
    if isnan(t_subida) && v <= 0
        t_subida = t;
        h_max = y;
    end
    if y <= 0
        break
    end
end
t_descida = t - t_subida;

%% Resultado
fprintf('subida %.3f s, descida %.3f s, altura max %.2f m\n', t_subida, t_descida, h_max);
