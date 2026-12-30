%% Moyses Nussenzveig, Fisica Basica 1 (4a ed.) - Problema 9.11
%% Caminhao Contra Carro No Cruzamento

%% Dados
m1 = 1000; v1 = 90 / 3.6;   % carro: 1 t a 90 km/h, eixo leste
m2 = 3000; v2 = 60 / 3.6;   % caminhao: 3 t a 60 km/h, eixo norte
mu = 0.5; g = 9.8;

%% Calculo
px = m1 * v1;
py = m2 * v2;

theta = atand(py / px);        % angulo da velocidade final, N de E
V = hypot(px, py) / (m1 + m2); % velocidade do conjunto apos a colisao
d = V^2 / (2 * mu * g);        % distancia ate parar (atrito)

%% Resultado
fprintf('theta = %.1f graus ao N de E\n', theta);
fprintf('V = %.2f m/s\n', V);
fprintf('d = %.1f m\n', d);
