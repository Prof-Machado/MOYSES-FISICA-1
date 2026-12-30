(* Problema 12.21 - A Escada Na Parede Lisa *)

(* Dados *)
mu = 0.4;

(* Cálculo *)
thetaMax = ArcTan[2 mu] 180/Pi;

(* Resultado *)
Print["mu = ", mu, ": theta maximo = ", N[thetaMax, 3], " graus com a parede"];
