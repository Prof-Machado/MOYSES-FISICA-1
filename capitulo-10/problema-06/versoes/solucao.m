%% Problema 10.6 - A Massa da Galáxia

%% Dados
vg = 200 * sqrt(3 / 5);    % velocidade de rotação da galáxia, km/s
Rg = 5e4 * 9.461e15;       % raio da órbita solar na galáxia, m
R = 1.496e11;              % 1 UA, m
v = 29.8;                  % velocidade orbital da Terra, km/s

%% Cálculo
razao = Rg * vg^2 / (R * v^2);

%% Resultado
fprintf('(a) vg = %.1f km/s; (b) Mg/Ms = %.2e\n', vg, razao);
