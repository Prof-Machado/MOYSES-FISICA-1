%% Problema 3.24 -- O Carro Na Pista Circular

%% Dados
v0 = 60/3.6;
v1 = 240/3.6;
R = 500.0;

%% Item (a): posicao tangencial em t = 1 s
at = (v1 - v0)/10;
s1 = v0 + at/2;

%% Item (b): aceleracao media entre t = 0 e t = 10 s
phi = (v0*10 + at*100/2)/R;
dv = [v1*cos(phi) - v0, v1*sin(phi)];
am = dv/10;
modulo_am = norm(am);
direcao = atan2d(am(2), am(1));

%% Resultado
fprintf('(a) s(1) = %.2f m\n', s1);
fprintf('(b) phi = %.1f graus\n', rad2deg(phi));
fprintf('    a media = (%.2f, %.2f) m/s^2\n', am(1), am(2));
fprintf('    |a| = %.2f m/s^2, a %.1f graus do leste\n', modulo_am, direcao);
