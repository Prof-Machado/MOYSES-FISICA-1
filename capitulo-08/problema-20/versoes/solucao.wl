(* Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 8.20 · A Inércia Da Energia *)

(* Dados *)
M = 1000.0; L = 10.0; m = 0.01; v = 400.0;

(* Cálculo *)
V = -m*v/M;
DX = V*L/v;
dx = m*L/M;

(* Resultado *)
Print["V = ", ScientificForm[V, 3], " m/s; dX = ", ScientificForm[DX, 3], " m; dx = ", ScientificForm[dx, 3], " m; soma = ", ScientificForm[DX + dx, 2]];
Print["(e) DX = -E*L/(M*c^2)    (f) E = m*c^2"];
