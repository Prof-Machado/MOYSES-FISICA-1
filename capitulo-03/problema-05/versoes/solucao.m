%% Dados
R = 6371.0;
dms = @(g, m) g + m/60;
latSP = -dms(23,33); lonSP = -dms(46,39);
latRJ = -dms(22,53); lonRJ = -dms(43,17);
latBH = -dms(19,55); lonBH = -dms(43,56);

%% Cálculo
phim = deg2rad(mean([latSP, latRJ, latBH]));
xySP = [0, 0];
xyRJ = [R*deg2rad(lonRJ - lonSP)*cos(phim), R*deg2rad(latRJ - latSP)];
xyBH = [R*deg2rad(lonBH - lonSP)*cos(phim), R*deg2rad(latBH - latSP)];

dist = @(p, q) hypot(p(1)-q(1), p(2)-q(2));
dSPRJ = dist(xySP, xyRJ);
dSPBH = dist(xySP, xyBH);
dRJBH = dist(xyRJ, xyBH);

al = atan2(xyRJ(2), xyRJ(1));
xb = xyBH(1)*cos(al) + xyBH(2)*sin(al);
yb = -xyBH(1)*sin(al) + xyBH(2)*cos(al);

%% Resultado
fprintf('(a) SP-RJ = %.0f km\n', dSPRJ);
fprintf('(a) SP-BH = %.0f km\n', dSPBH);
fprintf('(a) RJ-BH = %.0f km\n', dRJBH);
fprintf('(b) eixo SP->RJ a %.1f graus do leste; r_BH = (%.0f, %.0f) km, |r| = %.0f km\n', ...
    rad2deg(al), xb, yb, hypot(xb, yb));
