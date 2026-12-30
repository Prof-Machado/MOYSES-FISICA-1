(* Problema 4.2 -- O Acrobata Na Corda Bamba *)
(* Moyses Nussenzveig, Fisica Basica 1 (4a ed.) *)

(* Dados *)
m = 60.0; g = 9.8;
s = 0.30/10.0;

(* Calculo *)
T = m*g/(2*s);

(* Resultado *)
Print["sen(alfa) = ", s, ", T = ", Round[T], " N = ", Round[T/g], " kgf = ",
  NumberForm[T/(m g), {3, 1}], " pesos"];
