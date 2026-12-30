%% Problema 12.15 - Bola Rolando Sobre O Domo

%% Dados
c = 10/17;

%% Cálculo
theta = acosd(c);
theta_particula = acosd(2/3);

%% Resultado
fprintf('(a) cos(theta) = 10/17 -> theta = %.1f graus\n', theta);
fprintf('(b) v^2/[g(R+r)] = %.4f\n', c);
fprintf('particula sem rolar (comparacao): theta = %.1f graus\n', theta_particula);
