(* Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 11.6 · O Potencial Efetivo *)

(* Dados *)
(* Unidades: GMm = 1, l^2/m = 1 *)
U[r_]   := -1/r;
cen[r_] := 1/(2 r^2);
Vef[r_] := U[r] + cen[r];

(* Cálculo *)
sol = NMinimize[{Vef[r], 0.3 <= r <= 6}, r];

(* Resultado *)
Print["mínimo de V_ef em r = ", N[r /. sol[[2]], 3],
  " (esperado 1,00), V = ", N[sol[[1]], 3]];
