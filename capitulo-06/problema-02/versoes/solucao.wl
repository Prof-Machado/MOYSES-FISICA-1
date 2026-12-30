(* Problema 6.2 - O Suporte Retirado *)

(* Dados *)
g = 9.8;
M = 3.0;
m = 1.0;
d = 2.0;

(* Calculo *)
ve = Sqrt[2 (M - m) g d/(M + m)];
a = (M - m)/(M + m) g;
va = Sqrt[2 a d];

(* Resultado *)
Print["(a) v = ", N[ve, 3], " m/s"];
Print["(b) a = ", N[a, 3], " m/s^2, v = ", N[va, 3], " m/s"];
