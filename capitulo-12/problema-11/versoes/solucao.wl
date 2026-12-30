(* Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 12.11 *)
(* A Fita Métrica *)

(* Dados *)
m = 0.3; g = 9.8; s = 0.8;

(* Barra girando em torno de uma extremidade (I = (1/3) m L^2) *)
a = 2 g/3;
T = m g/3;
v2 = 2 a s;

(* Conferência energética: (3/4) m v^2 = m g s *)
ECinetica = (3/4) m v2;
EPotencial = m g s;

(* Resultado *)
Print["(a) a = ", N[a, 3]];
Print["(b) T = ", N[T, 3], " N"];
Print["(c) v^2 = ", N[v2, 5], "; (3/4) m v^2 = ", N[ECinetica, 5], " = m g s = ", N[EPotencial, 5]];
