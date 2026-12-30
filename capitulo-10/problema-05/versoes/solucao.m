%% Problema 10.5 - A Densidade do Sol

%% Dados
G = 6.67e-11;
T = 365.25 * 86400;        % período da Terra, s
alfa = deg2rad(0.55 / 2);  % semidiâmetro angular do Sol, rad

%% Cálculo
mu = 3 * pi / (G * T^2 * alfa^3);

%% Resultado
fprintf('alfa = %.4e rad; mu = %.0f kg/m3\n', alfa, mu);
