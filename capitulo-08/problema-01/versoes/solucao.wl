(* Moysés Nussenzveig, Física Básica 1 (4ª ed.) — Problema 8.1 *)
(* Separação dos Veículos Espaciais *)

(* Dados *)
m1 = 1000.0;
m2 = 2000.0;
K = 3000.0;

(* Cálculo *)
mu = m1 m2/(m1 + m2);
v = Sqrt[2 K/mu];
v1 = m2 v/(m1 + m2);
v2 = m1 v/(m1 + m2);

(* Resultado *)
Print["mu = ", N[mu, 4], " kg; v_rel = ", N[v, 4], " m/s; v1 = ", N[v1, 3],
  " m/s; v2 = ", N[v2, 3], " m/s"];
