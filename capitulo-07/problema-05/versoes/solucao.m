% Moysés Nussenzveig, Física Básica 1 (4a ed.) - Problema 7.5
% Conta no Aro

%% Dados
g = 9.8;    % aceleração da gravidade [m/s^2]
R = 0.5;    % raio do aro [m]
angulos = [30, 90, 180];

%% Cálculo e Resultado
% (a) o trabalho da força normal é nulo: N é sempre perpendicular ao deslocamento
% (b) v_B = sqrt(2 g R (1 - cos(theta)))
fprintf('(a) W_N = 0 (normal sempre perpendicular ao deslocamento)\n');
for theta = angulos
    v = sqrt(2 * g * R * (1 - cosd(theta)));
    fprintf('theta = %3d graus: v = %.3f m/s (R = %.1f m)\n', theta, v, R);
end
