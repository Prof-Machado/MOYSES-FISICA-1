(* Problema 13.8 - O desvio do fio de prumo *)

(* Dados *)
w = 7.29*10^-5; R = 6.37*10^6; g = 9.8;

(* Calculo *)
lambdaMax = 45;
deltaMax = (w^2 R/(2 g) Sin[2 lambdaMax Degree]) 180/Pi;

(* Resultado *)
Print["delta max = ", NumberForm[N[deltaMax], {4, 4}], " graus em lambda = ", lambdaMax];
