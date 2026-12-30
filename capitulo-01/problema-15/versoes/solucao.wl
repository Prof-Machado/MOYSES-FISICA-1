(* Problema 1.15 - O metodo de Aristarco *)

(* Dados *)
thetaAristarco = 87 Degree;    (* angulo medido por Aristarco *)
razaoReal = 389;                (* d_S/d_L real (Sol/Lua) *)

(* Calculo *)
razaoAristarco = 1 / Cos[thetaAristarco];
thetaReal = ArcCos[1 / razaoReal] / Degree;

(* Resultado *)
Print["(a) dS/dL = ", N[razaoAristarco, 3]];
Print["(b) theta real = ", N[thetaReal, 4], " graus"];
