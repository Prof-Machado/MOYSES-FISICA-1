(* Moysés Nussenzveig, Física Básica 1 (4ª ed.) — Problema 8.5 *)
(* O Remador e a Estaca *)

(* Dados *)
m = 75.0;
M = 150.0;
L = 3.0;
braco = 0.8;

(* Cálculo *)
d = m L/(m + M);

(* Resultado *)
Print["recuo da canoa = ", N[d, 3], " m"];
Print["falta = ", N[100 (d - braco), 3], " cm"];
