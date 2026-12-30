(* Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 5.18 *)
(* Sobrelevação Do Trilho *)

(* Dados *)
v = 30/3.6;              (* km/h -> m/s *)
R = 100; g = 9.8; d = 100; (* bitola em cm *)

(* Cálculo *)
tanTheta = v^2/(R*g);
h = d*Sin[ArcTan[tanTheta]];

(* Resultado *)
Print["tan(theta) = ", N[tanTheta, 3]];
Print["h          = ", N[h, 3], " cm"];
