(* Problema 4.8 -- O Martelo E O Prego *)
(* Moyses Nussenzveig, Fisica Basica 1 (4a ed.) *)

(* Dados *)
g = 9.8; v = 5.0; l = 0.01;

(* Calculo *)
h = v^2/(2 g);

(* Resultado *)
Print["h = ", NumberForm[h, {3, 2}], " m, razao = h/l = ", Round[h/l], "  ->  ordem 10^2"];
