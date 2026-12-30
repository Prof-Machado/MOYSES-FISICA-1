%% Moyses Nussenzveig, Fisica Basica 1 (4a ed.) - Problema 9.14
%% Deflexao De 90 Graus No Laboratorio

%% Dados
u = 1.0;
vm = [0, u / sqrt(3)];     % velocidade do centro de massa

%% Calculo
pM = [u, 0] - vm;          % p_M / m, momento da particula incidente / sua massa
theta = atan2d(-pM(2), pM(1));

lambda = dot(pM, pM) / (u^2 - dot(vm, vm));   % razao das massas M/m
v = hypot(pM(1), pM(2)) / lambda;

V = u / (1 + lambda);                         % velocidade do CM
vm_lab = vm - [V, 0]; aM_dir = pM / lambda - [V, 0];
theta_m = mod(atan2d(vm_lab(2), vm_lab(1)), 360);
theta_M = mod(atan2d(aM_dir(2), aM_dir(1)), 360);

%% Resultado
fprintf('theta = %.1f graus\n', theta);
fprintf('lambda = %.3f\n', lambda);
fprintf('v = %.4f u\n', v);
fprintf('theta_m'' = %.1f graus\n', theta_m);
fprintf('theta_M'' = %.1f graus\n', theta_M);
