(* Moysés Nussenzveig, Física Básica 1 (4a ed.) - Problema 7.2 *)
(* Trabalho da Força Magnética *)

(* Dados *)
v = {3.0, 1.0, 0.0}; B = {0.0, 0.0, 2.0}; q = 1.5;

(* Cálculo *)
F = q * Cross[v, B];
produto = F.v;

(* Resultado *)
Print["F = ", F, " N"];
Print["F . v = ", N[produto, 5]];
Print["Como F é sempre perpendicular a v (F = q v x B), W = 0"];
