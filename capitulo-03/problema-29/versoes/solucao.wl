(* Problema 3.29 -- Dois Trens Na Estacao *)

(* Item (a): velocidade relativa do trem 2 em relacao ao trem 1 *)
v21 = {-60, 60};
moduloV21 = Norm[v21];

(* Item (c): distancia minima -- trajetoria relativa r(t) = (2 - t, t) *)
(* d(t)^2 = (2-t)^2 + t^2 = 2t^2 - 4t + 4, minimo em t = 1 min *)
tMin = 1;
dMin = Norm[{2 - tMin, tMin}];

(* Resultado *)
Print["(a) v21 = (", v21[[1]], ", ", v21[[2]], ") km/h, |v21| = ",
  NumberForm[N[moduloV21], {3, 1}], " km/h"];
Print["(c) d min = ", NumberForm[N[dMin], {4, 3}], " km em t = ",
  NumberForm[N[tMin], {3, 2}], " min"];
