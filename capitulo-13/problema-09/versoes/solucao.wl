(* Problema 13.9 - Coriolis numa massa de ar *)

(* Dados *)
m = 1.29; v = 45/3.6; w = 7.29*10^-5; lam = 45 Degree;

(* Calculo *)
F = 2 m w v Sin[lam];
r = v/(2 w Sin[lam]);

(* Resultado *)
Print["(a) F = ", ScientificForm[N[F], 3], " N"];
Print["(b) r = ", NumberForm[N[r/10^3], {3, 0}], " km"];
