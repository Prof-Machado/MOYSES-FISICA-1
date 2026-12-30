(* Problema 12.16 - O Ioiô Puxado *)

(* Dados *)
M = 0.2; r = 0.01; R = 0.03; F = 0.5;
I = (1/2) M R^2;

(* Cálculo *)
alfa[phi_] := F (r - R Cos[phi Degree])/(I + M R^2);
phi0 = ArcCos[r/R] 180/Pi;

(* Resultado *)
Print["phi0 = ", N[phi0, 4], " graus"];
Print["alfa(0) = ", N[alfa[0], 4], " rad/s^2"];
Print["alfa(80) = ", N[alfa[80], 4], " rad/s^2"];
