(* Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 8.16 · Erguendo A Corrente *)

(* Dados *)
lam = 0.5; L = 1.5; v = 0.5; g = 9.8;

(* Cálculo *)
F[y_] := lam * g * y + lam * v^2;
W = Integrate[F[y], {y, 0, L}];

(* Resultado *)
Print["F0 = ", N[F[0]], " N; FL = ", N[F[L]], " N; razão = ", N[F[L] / F[0]], "; W = ", N[W], " J"];
