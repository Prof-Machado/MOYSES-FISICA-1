(* Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 8.15 · O Empuxo Do Avião A Jato *)

(* Dados *)
mdot = 150 * 1.3;
v = 900 / 3.6;
u = 600.0;

(* Cálculo *)
F = mdot * (u - v);
P = F * v;

(* Resultado *)
Print["(a) F = ", NumberForm[F, {10, 0}], " N = ", NumberForm[F / 9.8, {10, 0}], " kgf"];
Print["(b) P = ", ScientificForm[P, 3], " W = ", NumberForm[P / 746, {10, 0}], " hp"];
