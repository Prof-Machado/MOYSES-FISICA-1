(* Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 5.17 *)
(* Curva Sem Derrapar *)

(* Dados *)
mu = 0.6; g = 9.8; R = 30;

(* Cálculo *)
vMax = Sqrt[mu*g*R];

(* Resultado *)
Print["v = ", N[vMax, 3], " m/s"];
Print["  = ", N[vMax*3.6, 3], " km/h"];
