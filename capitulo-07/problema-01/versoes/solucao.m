% Moysés Nussenzveig, Física Básica 1 (4a ed.) - Problema 7.1
% Trabalho para Arrastar o Bloco

%% Dados
P = 100.0;          % peso do bloco [N]
mu = 0.4;           % coeficiente de atrito cinético
l = 2.0;            % deslocamento ao longo do plano [m]
theta = deg2rad(25);

%% Cálculo
F = mu * P / (cos(theta) + mu * sin(theta));
W = F * l * cos(theta);
W_atrito = mu * (P - F * sin(theta)) * l;

%% Resultado
fprintf('F = %.3f N\n', F);
fprintf('W = %.3f J\n', W);
fprintf('W pela fórmula mu*P*l/(1+mu*tan(theta)) = %.3f J\n', mu*P*l/(1 + mu*tan(theta)));
fprintf('Trabalho do atrito mu*N*l = %.3f J (todo dissipado em calor)\n', W_atrito);
