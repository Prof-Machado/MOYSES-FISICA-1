(* Moysés Nussenzveig, Física Básica 1 (4ª ed.) — Problema 8.2 *)
(* O Recuo do Rifle *)

(* Dados *)
m = 0.015;
v = 800.0;
M = 2.0;
dt = 0.05;

(* Cálculo *)
V = m v/M;
I = M V;
F = I/dt;

(* Resultado *)
Print["(a) V = ", N[V, 3], " m/s"];
Print["(b) I = ", N[I, 3], " N.s"];
Print["(c) F = ", N[F, 3], " N = ", N[F/9.8, 3], " kgf"];
