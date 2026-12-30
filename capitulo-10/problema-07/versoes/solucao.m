%% Problema 10.7 - O Buraco Negro de Laplace

%% Dados
G = 6.67e-11;
rho = 5520.0;       % densidade média terrestre, kg/m^3
c = 3.0e8;          % velocidade da luz, m/s
Dsol = 1.392e9;     % diâmetro do Sol, m

%% Cálculo
D = c * sqrt(3 / (2 * pi * G * rho));

%% Resultado
fprintf('D = %.3e m = %.0f diâmetros solares\n', D, D/Dsol);
