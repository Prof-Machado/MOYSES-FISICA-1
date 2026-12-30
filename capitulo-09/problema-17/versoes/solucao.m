%% Moyses Nussenzveig, Fisica Basica 1 (4a ed.) - Problema 9.17
%% A Reacao D + D -> P + T

%% Dados
mp = 1.0; md = 2.0; mt = 3.0; Ed = 3.0; Q = 4.0;
c = cosd(45);   % proton e triton emitidos a 45 graus do eixo de incidencia

%% Calculo
pd = sqrt(2 * md * Ed);

a = 2 * mp + 2 * mt;
b = -2 * pd * sqrt(2 * mp) * c;
k = 2 * md * Ed - 2 * mt * (Ed + Q);   % a*s^2 + b*s + k = 0, com s = sqrt(Ep)

s = (-b + sqrt(b^2 - 4 * a * k)) / (2 * a);
Ep = s^2;
Et = Ed + Q - Ep;

pp = sqrt(2 * mp * Ep);
pt = [pd - pp * c, -pp * sind(45)];
checa = dot(pt, pt) / (2 * mt);
angulo = atan2d(pt(2), pt(1));

%% Resultado
fprintf('Ep = %.3f MeV\n', Ep);
fprintf('Et = %.3f MeV\n', Et);
fprintf('|pt|^2 / 2mt = %.3f (conferencia = Et)\n', checa);
fprintf('angulo do triton = %.1f graus\n', angulo);
