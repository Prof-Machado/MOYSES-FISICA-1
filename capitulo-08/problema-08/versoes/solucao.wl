(* Moysés Nussenzveig, Física Básica 1 (4ª ed.) — Problema 8.8 *)
(* O Rojão que Explode *)

(* Dados *)
g = 9.8;
H = 25.0;

(* Cálculo (subida até H com ângulo de 45 graus, explosão no topo) *)
v0 = Sqrt[2 g H] / Sin[45 Degree];
vx = v0 Cos[45 Degree];
T = Sqrt[2 H/g];
xe = vx T;

v1 = (90 - xe)/T;
v2 = (0.15 vx - 0.10 v1)/0.05;
x2 = xe + v2 T;

d1 = v1 - vx;
d2 = v2 - vx;
E = 0.5 * 0.10 * d1^2 + 0.5 * 0.05 * d2^2;

(* Resultado *)
Print["vx = ", N[vx, 4], " m/s; T = ", N[T, 4], " s"];
Print["v1 = ", N[v1, 4], " m/s; v2 = ", N[v2, 4], " m/s"];
Print["(a) x2 = ", N[x2, 4], " m"];
Print["(b) variações de velocidade: ", N[d1, 3], " e ", N[d2, 3], " m/s"];
Print["(c) energia liberada E = ", N[E, 4], " J"];
