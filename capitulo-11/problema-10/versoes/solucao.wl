(* Moysés Nussenzveig, Física Básica 1 (4ª ed.) - Problema 11.10 - Força repulsiva em 1/r^3 *)

(* Dados *)
m = 1.0; A = 1.5; v0 = 2.0; b = 0.8;

(* Cálculo *)
r0 = Sqrt[b^2 + A^2/v0^2];
Vef = m v0^2/(2 r0^2) (b^2 + A^2/v0^2);

(* Resultado *)
Print["r0 = ", NumberForm[r0, {5, 4}], "; V_ef(r0) = ", NumberForm[Vef, {5, 4}],
  " = mv0^2/2 = ", NumberForm[0.5 m v0^2, {5, 4}]];
