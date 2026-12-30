% Moysés Nussenzveig, Física Básica 1 (4a ed.) - Problema 7.10
% Bolinhas no Triângulo

%% Dados
m = 0.1; g = 9.8; k = 20.0; l0 = 0.3;

%% Potencial em função do comprimento l
U = @(l) 0.5*k*(l - l0).^2 - sqrt(3)*m*g*l;

%% Pontos notáveis
l_eq = l0 + sqrt(3)*m*g/k;
l_max = l0 + 2*sqrt(3)*m*g/k;

%% Resultado
fprintf('l_eq = %.4f m\n', l_eq);
fprintf('U(l0) = %.5f J, U(l_max) = %.5f J (devem ser iguais)\n', U(l0), U(l_max));
fprintf('(c) faixa de oscilação: %.1f m <= l <= %.4f m\n', l0, l_max);
fprintf('(d) oscilação harmônica simples em torno de l_eq\n');
