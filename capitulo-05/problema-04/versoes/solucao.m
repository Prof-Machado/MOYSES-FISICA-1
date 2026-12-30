%% Problema 5.4 -- Bolinhas de Isopor Carregadas
% Moyses Nussenzveig, Fisica Basica 1 (4a ed.)

%% Dados
m = 0.5e-3;        % massa de cada bolinha (kg)
g = 9.8;           % aceleracao da gravidade (m/s^2)
L = 0.30;          % comprimento do fio (m)
k = 8.988e9;        % constante de Coulomb
theta = deg2rad(30); % semi-angulo de abertura dos fios

%% Calculo
% Separacao entre as bolinhas e forca eletrica de equilibrio
r = 2 * L * sin(theta);
F = m * g * tan(theta);

% F = k q^2 / r^2  =>  q = r sqrt(F/k)
q = r * sqrt(F / k);

%% Resultado
fprintf('r = %.2f m\n', r);
fprintf('F = %.3e N\n', F);
fprintf('q = %.2e C\n', q);
