(* Moysés Nussenzveig, Física Básica 1 (4ª ed.) - Problema 11.12 - O pêndulo cônico puxado pelo orifício *)

(* Dados *)
g = 9.8; d1 = 0.5; t1 = 30 Degree; t2 = 60 Degree;

(* Cálculo *)
L1 = d1/Sin[t1];
L2 = (L1^1.5 (Sin[t1]^2/Sqrt[Cos[t1]])/(Sin[t2]^2/Sqrt[Cos[t2]]))^(2/3);
w1 = Sqrt[g/(L1 Cos[t1])];
w2 = Sqrt[g/(L2 Cos[t2])];
d2 = L2 Sin[t2];

(* Resultado *)
Print["L2 = ", NumberForm[N[L2], {5, 4}], " m; puxado = ", NumberForm[N[L1 - L2], {4, 3}],
  " m; omega2/omega1 = ", NumberForm[N[w2/w1], {4, 3}], "; v2/v1 = ", NumberForm[N[w2 d2/(w1 d1)], {4, 3}],
  "; l conservado: ", NumberForm[N[w1 d1^2], {5, 4}], " = ", NumberForm[N[w2 d2^2], {5, 4}]];
