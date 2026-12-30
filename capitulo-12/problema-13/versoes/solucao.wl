(* Problema 12.13 - A Haste Que Cai *)

(* Dados *)
g = 9.8; d = 1.0;

(* Cálculo *)
omega[th_] := Sqrt[24 g/(7 d) Sin[th]];
alfa[th_] := 12 g/(7 d) Cos[th];

(* Verificação: d(1/2 omega^2)/dtheta = alfa *)
verificacao = Simplify[D[omega[th]^2/2, th] - alfa[th]] == 0;

(* Resultado *)
Print["theta = 90 graus: omega = ", N[omega[Pi/2], 4], " rad/s"];
Print["theta = 0 graus: alfa = ", N[alfa[0], 5], " rad/s^2"];
Print["verificacao (derivada = alfa): ", verificacao];
