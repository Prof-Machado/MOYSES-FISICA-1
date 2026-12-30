%% Moyses Nussenzveig, Fisica Basica 1 (4a ed.) - Problema 9.20
%% O Modelo De Newton Para A Resistencia Do Ar

%% Dados
rho = 1.2;   % densidade do ar (kg/m^3)
A = 0.5;     % area frontal (m^2)
v = 10.0;    % velocidade (m/s)

%% Calculo
n = 1e25;          % densidade numerica de moleculas (1/m^3)
m = rho / n;       % massa de cada molecula
F = (n * A * v) * (2 * m * v);   % taxa de transferencia de momento (n A v moleculas/s, cada uma leva 2 m v)

F_formula = 2 * rho * v^2 * A;   % forma fechada: F = 2 rho v^2 A

%% Resultado
fprintf('F = %.2f N\n', F);
fprintf('2 rho v^2 A = %.2f N\n', F_formula);
