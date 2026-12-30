(* Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 11.3 · Momento Angular De Duas Partículas *)

(* Dados *)
m1 = 2.0; m2 = 7.0;
r1 = {0.18905338, -0.52274844, -0.41306354};
r2 = {-2.44146738, 1.79970738, 1.14416587};
v1 = {-0.32542284, 0.77380659, 0.28121067};
v2 = {-0.55382284, 0.97756745, -0.31055655};

(* Momento angular total em relação ao centro de massa *)
m = m1 + m2;
r = (m1 r1 + m2 r2)/m;
v = (m1 v1 + m2 v2)/m;
l = m1 Cross[r1 - r, v1 - v] + m2 Cross[r2 - r, v2 - v];

(* Momento angular relativo: L_CM = mu (r x v), mu = m1 m2 / (m1 + m2) *)
mu = m1 m2/m;
lRel = mu Cross[r2 - r1, v2 - v1];

(* Resultado *)
Print["L = ", N[l, 7]];
Print["mu r x v = ", N[lRel, 7]];
