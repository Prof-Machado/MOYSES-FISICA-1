(* Problema 7.20 - O Looping *)

(* Dados *)
R = 1.0;

(* Ângulo que falta até o topo: cos(theta) = 2(h - R)/(3R) *)
thetaDois  = ArcCos[2*(2*R - R)/(3*R)]/Degree;
thetaLim   = 90;
thetaDoisEMeio = 0;

(* Resultado *)
Print["h = 2R: theta = ", NumberForm[N[thetaDois], {3, 1}], " graus"];
Print["h -> R: theta -> ", thetaLim, " graus"];
Print["h = 2,5R: theta = ", thetaDoisEMeio, " graus"];
