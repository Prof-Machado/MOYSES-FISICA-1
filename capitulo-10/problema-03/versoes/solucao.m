%% Problema 10.3 - Energia na Órbita Circular

%% Dados
GM = 4e14;      % GM do corpo central, m^3/s^2
m = 1.0;        % massa do satélite (unitária)
raios = [7e6, 2.8e7];

%% Cálculo e Resultado
for r = raios
    v = sqrt(GM / r);
    U = -GM * m / r;
    E = 0.5 * m * v^2 + U;
    fprintf('r = %.1e: E/U = %.3f; v*sqrt(r) = %.3e\n', r, E/U, v*sqrt(r));
end
