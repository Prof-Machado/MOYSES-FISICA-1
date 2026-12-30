(* Problema 6.14 - O Pendulo a Meia Velocidade *)

(* Calculo *)
c = 0.5 + 1/8;
theta = ArcCos[c] 180/Pi;

(* Resultado *)
Print["cos(theta) = ", N[c, 4]];
Print["theta = ", N[theta, 4], " graus"];
