(* Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 5.15 *)
(* Equilíbrio No Plano De 45° *)

(* Dados *)
M = 10.0; mu = 0.5; alpha = 45 Degree;

(* Cálculo *)
mMin = M*(Sin[alpha] - mu*Cos[alpha]);
mMax = M*(Sin[alpha] + mu*Cos[alpha]);

(* Resultado *)
Print["m min = ", N[mMin, 3], " kg"];
Print["m max = ", N[mMax, 3], " kg"];
