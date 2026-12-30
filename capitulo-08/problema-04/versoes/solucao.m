%% Moysés Nussenzveig, Física Básica 1 (4ª ed.) — Problema 8.4
%% A Troca da Bola entre Patinadores

%% Dados (momentos p = m*v, em kg.m/s; eixo x = leste, eixo y = norte)
s = sind(10);
c = cosd(10);

ela0 = 51 * 0.5 * [s, c];
ele0 = 51 * 0.5 * [-s, c];
ela1 = 50 * 0.51 * [-s, c];

%% Cálculo
ele1 = ela0 + ele0 - ela1;
ang  = atan2d(ele1(1), ele1(2));
v    = hypot(ele1(1), ele1(2)) / 52;
dp   = ele1 - ele0;

%% Resultado
fprintf('(a) direcao de ele depois: %.1f graus a E do N\n', ang);
fprintf('(b) v = %.3f m/s\n', v);
fprintf('(c) dp = [%.2f, %.2f] kg.m/s\n', dp(1), dp(2));
fprintf('(d) p da bola = [%.2f, %.2f] kg.m/s\n', dp(1), dp(2));
