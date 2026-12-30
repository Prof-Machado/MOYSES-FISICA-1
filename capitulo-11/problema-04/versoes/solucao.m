%% Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 11.4 · Os Patinadores Que Dão As Mãos

%% Dados
m = 60.0; v = 5.0; d = 1.4;
r1 = [0,  d/2, 0]; r2 = [0, -d/2, 0];
p1 = m * [v, 0, 0]; p2 = m * [-v, 0, 0];
origens = {[0 0 0], [3.0 -2.0 0]};

%% Momento angular total (independente do polo escolhido)
for k = 1:numel(origens)
    O = origens{k};
    L = cross(r1 - O, p1) + cross(r2 - O, p2);
    fprintf('L em relação a [%.1f %.1f %.1f] = [%.0f %.0f %.0f]\n', O(1), O(2), O(3), L(1), L(2), L(3));
end

%% Momento de inércia e velocidade angular após se segurarem (patinação em par)
I = 2 * m * (d/2)^2;
omega = 420 / I;

%% Resultado
fprintf('I = %.1f; omega = %.2f rad/s\n', I, omega);
fprintf('(a) L = 2 m v (d/2) = 420 kg m^2/s, perpendicular à pista\n');
fprintf('(b) omega = L / (2 m (d/2)^2) = 7.1 rad/s\n');
