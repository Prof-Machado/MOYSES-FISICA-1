(* Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 9.3 · Colisão Elástica Vista Do CM *)

(* Dados *)
m1 = 2.0; m2 = 5.0;
v1 = 3.0; v2 = -1.0;

(* Cálculo *)
M = m1 + m2;
V = (m1*v1 + m2*v2)/M;
v1f = ((m1 - m2)*v1 + 2*m2*v2)/M;
v2f = (2*m1*v1 + (m2 - m1)*v2)/M;
vri = v2 - v1;

v1iCM = v1 - V;
v1fCM = v1f - V;
v2iCM = v2 - V;
v2fCM = v2f - V;
Vdepois = (m1*v1f + m2*v2f)/M;

(* Resultado *)
Print["V antes = ", NumberForm[V, {10, 4}], ", depois = ", NumberForm[Vdepois, {10, 4}]];
Print["v1i' = ", NumberForm[v1iCM, {10, 4}], " = ", NumberForm[-m2/M*vri, {10, 4}],
  "; v1f' = ", NumberForm[v1fCM, {10, 4}], "; v2i' = ", NumberForm[v2iCM, {10, 4}],
  "; v2f' = ", NumberForm[v2fCM, {10, 4}]];
Print["(b) v1i' = -(m2/M) vri,  v2i' = (m1/M) vri"];
Print["(c) v1f' = -v1i',  v2f' = -v2i',  vrf = -vri"];
