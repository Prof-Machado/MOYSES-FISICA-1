(* Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 5.13 *)
(* Bloco Na Prancha Inclinada *)

(* Dados *)
g = 9.8;
th = ArcSin[1.03/2];  (* ângulo de equilíbrio iminente (velocidade constante) *)
a = 2*2/2.2^2;        (* aceleração observada no segundo trecho (a = 2 L/t^2) *)

(* Cálculo *)
mue = Tan[th];
muc = (Sin[th] - a/g)/Cos[th];

(* Resultado *)
Print["theta = ", N[th/Degree, 3], " graus"];
Print["mu_e  = ", N[mue, 3]];
Print["a     = ", N[a, 4], " m/s^2"];
Print["mu_c  = ", N[muc, 3]];
