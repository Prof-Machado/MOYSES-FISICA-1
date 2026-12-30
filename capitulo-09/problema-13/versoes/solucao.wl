(* Moyses Nussenzveig, Fisica Basica 1 (4a ed.) - Problema 9.13 *)
(* Atomo Contra Molecula De Hidrogenio *)

(* Dados *)
v = 1;
c = Cos[45 Degree];   (* angulo de espalhamento do atomo incidente, no lab *)

(* Calculo *)
v1 = (Sqrt[2] + Sqrt[14])/6 v;   (* velocidade do atomo apos o choque *)

p2 = {v - v1 c, -v1 c};          (* 2 m v2 / m, conservacao de momento *)
v2 = Norm[p2]/2;
phi = ArcTan[p2[[1]], p2[[2]]] 180/Pi;

energia = v1^2 + 2 v2^2;         (* deve valer v^2 = 1 (conservacao) *)

(* Resultado *)
Print["v1 = ", N[v1, 5], " v"];
Print["v2 = ", N[v2, 5], " v"];
Print["phi = ", N[phi, 3], " graus"];
Print["energia (conferencia) = ", N[energia, 7]];
