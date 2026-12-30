%% Problema 1.5 - Graos de areia e atomos num grao
clear; clc;

%% Dados
praia = [4000, 100, 3];   % m, comprimento x largura x profundidade
d = 0.5e-3;               % m, diametro de um grao
densidade = 2650;         % kg/m^3, massa especifica da silica
massaMolar = 60;          % g/mol, SiO2
NA = 6.02e23;              % 1/mol, Avogadro

%% Calculo: (a) graos na praia
V = prod(praia);               % m^3 de areia
vg = pi * d^3 / 6;             % m^3, volume de um grao
Ng = 0.6 * V / vg;              % fracao de empacotamento 60%

%% Calculo: (b) atomos num grao
m = densidade * vg * 1e3;      % g, massa de um grao
Na = 3 * m / massaMolar * NA;   % 3 atomos por molecula de SiO2

%% Resultado
fprintf('(a) graos na praia  N_g = %.1e\n', Ng);
fprintf('(b) atomos num grao N_a = %.1e\n', Na);
fprintf('N_a / N_g = %.0f\n', Na / Ng);
