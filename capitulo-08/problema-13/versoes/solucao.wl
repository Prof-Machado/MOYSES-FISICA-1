(* Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 8.13 · O Lançamento do Saturno V *)

(* Dados *)
F = 3.4*10^7;
dm = 2.1*10^6/150;
M = 2.8*10^6;
g = 9.8;

(* Cálculo *)
ve = F/dm;
a = F/M - g;

(* Resultado *)
Print["dm/dt = ", N[dm, 5], " kg/s"];
Print["(a) ve = ", N[ve, 5], " m/s = ", N[ve/1000, 3], " km/s"];
Print["(b) a = ", N[a, 5], " m/s^2"];
