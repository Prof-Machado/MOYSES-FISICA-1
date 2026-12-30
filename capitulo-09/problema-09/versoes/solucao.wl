(* Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 9.9 · A Perícia Do Acidente *)

(* Dados *)
muC = 0.6; g = 9.8; d = 10.5;

(* Cálculo *)
V = Sqrt[2*muC*g*d];
v = 3600*V/2400;

(* Resultado *)
Print["V = ", NumberForm[V, {10, 2}], " m/s; v = ", NumberForm[v, {10, 2}],
  " m/s = ", NumberForm[3.6*v, {10, 1}], " km/h"];
Print["V = Sqrt[2 muC g d] = 11,1 m/s"];
Print["v = (3600/2400) V = 16,7 m/s = 60 km/h"];
