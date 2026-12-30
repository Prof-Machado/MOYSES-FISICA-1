(* Moyses Nussenzveig, Fisica Basica 1 (4a ed.) - Problema 9.12 *)
(* Deflexao De 60 Graus No Cm *)

(* Dados *)
v0 = 1;
chi = 60 Degree;   (* desvio no referencial do centro de massa *)

(* Calculo *)
v1 = v0/2 {1 + Cos[chi], Sin[chi]};    (* particula incidente, no lab *)
v2 = v0/2 {1 - Cos[chi], -Sin[chi]};   (* particula alvo, no lab *)

theta1 = ArcTan[v1[[1]], v1[[2]]] 180/Pi;
theta2 = ArcTan[v2[[1]], v2[[2]]] 180/Pi;

(* Resultado *)
Print["theta1 = ", N[theta1, 3], " graus, v1 = ", N[Norm[v1], 4], " v0"];
Print["theta2 = ", N[theta2, 3], " graus, v2 = ", N[Norm[v2], 4], " v0"];
