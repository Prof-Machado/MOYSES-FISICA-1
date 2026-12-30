(* Moysés Nussenzveig, Física Básica 1 (4a ed.) - Problema 7.9 *)
(* Oscilador Isotrópico *)

(* Dados *)
k = 2.0; r = {0.3, -1.1, 0.8};

(* Cálculo *)
F = -k*r;
FxR = Cross[F, r];

(* Resultado *)
Print["F = ", F];
Print["F x r = ", FxR, " (paralela a r)"];
Print["|F| = ", N[Norm[F], 5], " = k|r| = ", N[k*Norm[r], 5]];
Print["F = -Grad[U] = -k r: força central, |F| = kr (Hooke)"];
