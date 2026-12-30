(* Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 12.10 *)
(* Plano Inclinado com Polia *)

(* Dados *)
m = 2.0; mp = 3.0; M = 1.0; th = 30 Degree; h = 1.5; g = 9.8;

(* Conservação de energia *)
v = Sqrt[2 g h (mp - m Sin[th])/(m + mp + M/2)];

(* Conferência por dinâmica (aceleração constante) *)
a = g (mp - m Sin[th])/(m + mp + M/2);
vDinamica = Sqrt[2 a h];

(* Resultado *)
Print["v = ", N[v, 5], " m/s; por dinâmica Sqrt[2ah] = ", N[vDinamica, 5]];
