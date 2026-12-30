(* Problema 12.15 - Bola Rolando Sobre O Domo *)

(* Dados *)
c = 10/17;

(* Cálculo *)
theta = ArcCos[c] 180/Pi;
thetaParticula = ArcCos[2/3] 180/Pi;

(* Resultado *)
Print["(a) cos(theta) = 10/17 -> theta = ", N[theta, 3], " graus"];
Print["(b) v^2/[g(R+r)] = ", N[c, 4]];
Print["particula sem rolar (comparacao): theta = ", N[thetaParticula, 3], " graus"];
