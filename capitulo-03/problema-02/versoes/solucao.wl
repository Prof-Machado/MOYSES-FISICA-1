(* Dados *)
d = {-1290.0, 1630.0};

(* Cálculo *)
dist = Norm[d];
ang = ArcTan[1630, 1290] * 180/Pi;
vb = 1630 / (2 + 10/60);
vc = d / 4;
vm = dist / 4;

(* Resultado *)
Print["(a) |d| = ", Round[dist], " km, ", N[ang, 3], " graus a oeste do norte"];
Print["(b) v = ", Round[vb], " km/h para o norte"];
Print["(c) v = (", N[vc[[1]], 4], ", ", N[vc[[2]], 4], ") km/h, |v| = ", Round[vm], " km/h"];
