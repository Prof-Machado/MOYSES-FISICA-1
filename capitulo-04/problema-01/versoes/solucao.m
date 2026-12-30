%% Problema 4.1 -- Tres Forcas Em Equilibrio
% Moyses Nussenzveig, Fisica Basica 1 (4a ed.)

%% Dados
F1 = [-3.25895576, -0.87358646];
F2 = [ 8.31861996,  3.29573875];
F3 = -(F1 + F2);

%% Calculo
ang = @(a, b) acos(dot(a, b) / (norm(a) * norm(b)));
r = [norm(F1) / sin(ang(F2, F3)), ...
     norm(F2) / sin(ang(F3, F1)), ...
     norm(F3) / sin(ang(F1, F2))];

%% Resultado
fprintf('verificacao com forcas de exemplo: %.6f  %.6f  %.6f\n', r(1), r(2), r(3));
fprintf('F1 + F2 + F3 = 0: triangulo de forcas, angulos internos 180-theta_ij\n');
fprintf('|F1|/sin(theta_23) = |F2|/sin(theta_31) = |F3|/sin(theta_12)\n');
