(* Problema 4.5 -- Tres Fios No Teto *)
(* Moyses Nussenzveig, Fisica Basica 1 (4a ed.) *)

(* Dados *)
g = 9.8;
m1 = 100; m2 = 300;

(* Calculo *)
T1 = m1 g/Sin[30 Degree];
T2 = T1 Cos[30 Degree];
theta = ArcTan[m2 g, T2];
T3 = Sqrt[T2^2 + (m2 g)^2];

(* Resultado *)
Print["T1 = ", Round[T1], " N, T2 = ", Round[T2], " N, T3 = ", Round[T3],
  " N, theta = ", NumberForm[theta 180/Pi, {4, 2}], " graus"];
