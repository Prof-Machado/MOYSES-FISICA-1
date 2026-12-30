(* Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 5.21 *)
(* Elétron No Campo Da Terra *)

(* Dados *)
e = 1.602*10^-19; me = 9.109*10^-31; B = 5*10^-5; vPot = 250;

(* Cálculo *)
f = e*B/(2*Pi*me);
v = Sqrt[2*e*vPot/me];
r = me*v/(e*B);

(* Resultado *)
Print["omega = ", N[2*Pi*f, 4], " rad/s"];
Print["f     = ", N[f, 4], " Hz"];
Print["v     = ", N[v, 4], " m/s"];
Print["r     = ", N[r, 4], " m"];
