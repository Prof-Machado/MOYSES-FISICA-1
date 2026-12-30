(* Moyses Nussenzveig, Fisica Basica 1 (4a ed.) - Problema 9.19 *)
(* Discos No Colchao De Ar (massas iguais, choque elastico com parametro de impacto b) *)

(* Caso particular: b = a (raio dos discos) *)
q = 1/2;                        (* q = b / 2a *)
alfa = ArcSin[q];
chi = Pi - 2 alfa;              (* desvio no CM *)

theta1 = (chi/2) 180/Pi;        (* disco incidente *)
theta2 = alfa 180/Pi;           (* disco atingido *)
v1 = 1/2;                       (* v1 = v Cos[theta1], com theta1 = 60 graus *)
v2 = Sqrt[3]/2;                 (* v2 = v Cos[theta2], com theta2 = 30 graus *)

(* Resultado *)
Print["b = a: chi = ", N[chi 180/Pi, 3], " graus"];
Print["theta1 = ", N[theta1, 2], " graus; theta2 = ", N[theta2, 2], " graus"];
Print["v1 = ", N[v1, 3], " v; v2 = ", N[v2, 3], " v"];
