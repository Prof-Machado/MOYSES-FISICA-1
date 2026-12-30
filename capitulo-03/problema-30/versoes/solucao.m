%% Problema 3.30 -- Ida E Volta Com Vento

%% Dados
razoes_vb = [0.2, 0.5, 0.8];
theta = linspace(0, 2*pi, 400);

%% Calculo e Resultado
for b = razoes_vb
    r = sqrt(1 - b^2*sin(theta).^2)/(1 - b^2);
    t_par_perp = 1/sqrt(1 - b^2);
    fprintf('v/V = %.1f: t/t0 de %.3f a %.3f; t_par/t_perp = %.3f\n', ...
        b, min(r), max(r), t_par_perp);
end
