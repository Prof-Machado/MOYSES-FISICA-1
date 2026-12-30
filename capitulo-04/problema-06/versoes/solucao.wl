(* Problema 4.6 -- Bala Que Penetra Na Arvore *)
(* Moyses Nussenzveig, Fisica Basica 1 (4a ed.) *)

(* Dados *)
m = 0.020; v = 500.0; d = 0.10; g = 9.8;

(* Calculo *)
F = m v^2/(2 d);

(* Resultado *)
Print["F = ", Round[F], " N = ", Round[F/g], " kgf"];
