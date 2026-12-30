(* Moysés Nussenzveig, Física Básica 1 (4ª ed.) - Problema 11.9 - Espalhamento de Rutherford *)

(* Dados *)
kappa = 1.0; m = 1.0; v0 = 1.0;
b = Range[0, 6, 6/299];

(* Cálculo *)
r0 = (kappa/(m v0^2)) (1 + Sqrt[1 + (m v0^2 #/kappa)^2]) & /@ b;
idx = 101;
Vef = kappa/r0[[idx]] + m v0^2 b[[idx]]^2/(2 r0[[idx]]^2);

(* Resultado *)
Print["b = ", NumberForm[b[[idx]], {4, 2}], ": r0 = ", NumberForm[r0[[idx]], {5, 4}],
  "; V_ef(r0) = ", NumberForm[Vef, {5, 4}], " = mv0^2/2 = ", 0.5 m v0^2];
