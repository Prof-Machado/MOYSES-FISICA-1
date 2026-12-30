(* Moysés Nussenzveig, Física Básica 1 (4ª ed.) — Problema 8.3 *)
(* O Recuo do Canhão *)

(* Dados *)
m = 50.0;
v = 300.0;
M = 5000.0;
mu = 0.7;
g = 9.8;

(* Cálculo *)
V = m v Cos[30 Degree]/M;
d = V^2/(2 mu g);

(* Resultado *)
Print["(a) V = ", N[V, 4], " m/s"];
Print["(b) d = ", N[d, 4], " m"];
