%% Problema 1.8 - Materia no universo
clear; clc;

%% Dados
R = 1e26;      % m, raio do universo observavel
mH = 1.67e-27; % kg, massa do atomo de hidrogenio
rNucleo = 1.2e-15;  % m, raio de um nucleon

%% Calculo
V = 4/3 * pi * R^3;
M = 3 * mH * V;                 % (a) massa total
N = 3 * V;                       % (b) numero de nucleons
rho_u = 3 * mH;                  % kg/m^3, densidade media do universo
rho_n = mH / (4/3 * pi * rNucleo^3);  % kg/m^3, densidade nuclear

%% Resultado
fprintf('(a) M = %.1e kg\n', M);
fprintf('(b) N = %.1e nucleons\n', N);
fprintf('(c) rho_U = %.1e kg/m^3, rho_nuc = %.1e kg/m^3, razao = %.0e\n', ...
    rho_u, rho_n, rho_u/rho_n);
