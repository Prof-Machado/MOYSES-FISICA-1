%% Moyses Nussenzveig, Fisica Basica 1 (4a ed.) - Problema 9.18
%% Identificando O Nucleo Alvo

%% Dados
k = 0.946;            % v'/v observado, para deflexao de 60 graus
th = deg2rad(60);

%% Calculo
a = 1 - k^2;
b = -(2 * k^2 - k);
c = -(k^2 - k + 1);

A = (-b + sqrt(b^2 - 4 * a * c)) / (2 * a);   % A = M / m_p (razao de massas)
checa = (cos(th) + sqrt(A^2 - sin(th)^2)) / (1 + A);

%% Resultado
fprintf('A = %.3f\n', A);
fprintf('confere: %.4f (deve igualar k = %.3f)\n', checa, k);
