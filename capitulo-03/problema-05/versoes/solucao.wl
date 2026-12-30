(* Dados *)
R = 6371.0;
dms[g_, m_] := g + m/60;
latSP = -dms[23, 33]; lonSP = -dms[46, 39];
latRJ = -dms[22, 53]; lonRJ = -dms[43, 17];
latBH = -dms[19, 55]; lonBH = -dms[43, 56];

(* Cálculo *)
phim = Mean[{latSP, latRJ, latBH}] Degree;
xySP = {0, 0};
xyRJ = {R (lonRJ - lonSP) Degree Cos[phim], R (latRJ - latSP) Degree};
xyBH = {R (lonBH - lonSP) Degree Cos[phim], R (latBH - latSP) Degree};

dist[p_, q_] := Norm[p - q];
dSPRJ = dist[xySP, xyRJ];
dSPBH = dist[xySP, xyBH];
dRJBH = dist[xyRJ, xyBH];

al = ArcTan[xyRJ[[1]], xyRJ[[2]]];
xb = xyBH[[1]] Cos[al] + xyBH[[2]] Sin[al];
yb = -xyBH[[1]] Sin[al] + xyBH[[2]] Cos[al];

(* Resultado *)
Print["(a) SP-RJ = ", Round[dSPRJ], " km"];
Print["(a) SP-BH = ", Round[dSPBH], " km"];
Print["(a) RJ-BH = ", Round[dRJBH], " km"];
Print["(b) eixo SP->RJ a ", N[al*180/Pi, 3], " graus do leste; r_BH = (", Round[xb], ", ", Round[yb],
      ") km, |r| = ", Round[Norm[{xb, yb}]], " km"];
