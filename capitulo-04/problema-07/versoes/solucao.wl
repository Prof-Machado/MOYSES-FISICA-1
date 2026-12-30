(* Problema 4.7 -- O Salto Da Pulga *)
(* Moyses Nussenzveig, Fisica Basica 1 (4a ed.) *)

(* Dados *)
mkg = 2*10^-6; H = 0.50; s = 1*10^-3;

(* Calculo *)
razao = 1 + H/s;

(* Resultado *)
Print["N = ", Round[razao], " mg = ", ScientificForm[razao*mkg, 3], " kgf"];
