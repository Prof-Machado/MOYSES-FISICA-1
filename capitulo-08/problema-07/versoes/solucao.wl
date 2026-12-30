(* Moysés Nussenzveig, Física Básica 1 (4ª ed.) — Problema 8.7 *)
(* O Gafanhoto na Folha *)

(* Dados *)
v = 4.0;
g = 9.8;
L = 0.30;

(* Cálculo (limite angular em que o alcance relativo ultrapassa a folha) *)
lim = ArcSin[L g/(1.25 v^2)] / Degree / 2;

(* Resultado *)
Print["theta < ", N[lim, 3], " graus ou theta > ", N[90 - lim, 4], " graus"];
