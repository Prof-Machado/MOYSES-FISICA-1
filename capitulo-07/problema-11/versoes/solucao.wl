(* Moysés Nussenzveig, Física Básica 1 (4a ed.) - Problema 7.11 *)
(* Escapar da Terra *)

(* Dados *)
G = 6.674*^-11; M = 5.972*^24; R = 6.371*^6; m = 1.0;

(* Cálculo (integral exata da força gravitacional de R a infinito) *)
Wexata = Integrate[G*M*m/r^2, {r, R, Infinity}];

Wteorico = G*M*m/R;
mgR = (G*M/R^2)*m*R;

(* Resultado *)
Print["integral exata = ", N[Wexata, 5], " J"];
Print["GMm/R = ", N[Wteorico, 5], " J"];
Print["mgR = ", N[mgR, 5], " J"];
