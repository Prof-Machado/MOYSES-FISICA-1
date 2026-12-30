(* Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 9.4 · Massa Reduzida E Energia Interna *)

(* Dados *)
(* Vetores de velocidade arbitrários em 3D, usados apenas para verificar *)
(* numericamente a identidade geral abaixo (vale para quaisquer v1, v2). *)
m1 = 2.0; m2 = 3.0;
v1 = {0.34, -1.19, 0.47};
v2 = {-0.80, 0.14, 1.05};

(* Cálculo *)
M = m1 + m2;
mu = m1*m2/M;
V = (m1*v1 + m2*v2)/M;
vr = v2 - v1;

T = 0.5*m1*v1.v1 + 0.5*m2*v2.v2;
Tint = 0.5*m1*(v1 - V).(v1 - V) + 0.5*m2*(v2 - V).(v2 - V);

(* Resultado *)
Print["T = ", NumberForm[T, {10, 6}], "; T' + MV^2/2 = ",
  NumberForm[Tint + 0.5*M*V.V, {10, 6}], "; T' = ", NumberForm[Tint, {10, 6}],
  " = mu vr^2/2 = ", NumberForm[0.5*mu*vr.vr, {10, 6}]];
Print["(a) p1' = -mu vr = -p2',  mu = m1 m2 / M"];
Print["(b) T1 + T2 = T1' + T2' + (1/2) M vCM^2"];
Print["(c) T1' + T2' = (1/2) mu vr^2,  Q = Delta((1/2) mu vr^2)"];
