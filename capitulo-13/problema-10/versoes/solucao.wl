(* Problema 13.10 - Deflexao gravitacional da luz *)

(* Dados *)
G = 6.674*10^-11; M = 1.99*10^30; R = 6.95*10^8; c = 2.998*10^8; l = 10^7;

(* Calculo *)
g = G M/R^2;
theta = G M l/(2 (c R)^2);

(* Resultado *)
Print["g = ", NumberForm[N[g], {4, 1}], " m/s^2"];
Print["theta = ", ScientificForm[N[theta], 3], " rad = ", ScientificForm[N[theta 180/Pi*3600], 2], " segundos de arco"];
