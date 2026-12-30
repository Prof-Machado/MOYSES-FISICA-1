(* Moysés Nussenzveig, Física Básica 1 (4a ed.) - Problema 7.7 *)
(* Trabalho num Quadrado *)

(* Dados *)
vertices = {{0, 0}, {1, 0}, {1, 1}, {0, 1}, {0, 0}};

trabalhoNoCaminho[F_, pontos_] := Total[Table[
   With[{p0 = pontos[[k]], p1 = pontos[[k + 1]]},
    With[{x = p0[[1]] + (p1[[1]] - p0[[1]])*t, y = p0[[2]] + (p1[[2]] - p0[[2]])*t},
     Integrate[F[x, y][[1]]*(p1[[1]] - p0[[1]]) + F[x, y][[2]]*(p1[[2]] - p0[[2]]), {t, 0, 1}]]],
   {k, 1, Length[pontos] - 1}]];

(* Cálculo *)
F1[x_, y_] := {10 y, -10 x};
F2[x_, y_] := {10 y, 10 x};
W1 = trabalhoNoCaminho[F1, vertices];
W2 = trabalhoNoCaminho[F2, vertices];

(* Resultado *)
Print["W1 (F1 = 10y i - 10x j) = ", N[W1], " J -> não conservativa"];
Print["W2 (F2 = 10y i + 10x j) = ", N[W2], " J -> conservativa, U = -10xy"];
