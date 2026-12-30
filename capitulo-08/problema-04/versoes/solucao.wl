(* Moysés Nussenzveig, Física Básica 1 (4ª ed.) — Problema 8.4 *)
(* A Troca da Bola entre Patinadores *)

(* Dados (momentos p = m*v, em kg.m/s; eixo x = leste, eixo y = norte) *)
s = Sin[10 Degree];
c = Cos[10 Degree];

ela0 = 51 * 0.5 * {s, c};
ele0 = 51 * 0.5 * {-s, c};
ela1 = 50 * 0.51 * {-s, c};

(* Cálculo *)
ele1 = ela0 + ele0 - ela1;
ang = N[ArcTan[ele1[[2]], ele1[[1]]] / Degree, 3];
v = Norm[ele1] / 52;
dp = ele1 - ele0;

(* Resultado *)
Print["(a) direção de ele depois: ", ang, " graus a E do N"];
Print["(b) v = ", N[v, 3], " m/s"];
Print["(c) dp = ", N[dp, 3], " kg.m/s"];
Print["(d) p da bola = ", N[dp, 3], " kg.m/s"];
