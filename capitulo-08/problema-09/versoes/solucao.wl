(* Moysés Nussenzveig, Física Básica 1 (4ª ed.) — Problema 8.9 *)
(* A Mina de Três Fragmentos *)

(* Dados *)
m = 0.1;
E = 4000.0;

(* Cálculo *)
v2 = Sqrt[E/(0.5 m 8)];
v1 = 2 v2;
v3 = Sqrt[3] v2;

p = m (v1 {-1, 0}
     + v2 {Cos[60 Degree], Sin[60 Degree]}
     + v3 {Cos[-30 Degree], Sin[-30 Degree]});

(* Resultado *)
Print["v1 = ", N[v1, 3], " m/s; v2 = ", N[v2, 3], " m/s; v3 = ", N[v3, 4], " m/s"];
Print["momento total = ", N[p, 9], " kg.m/s (aprox. zero)"];
