(* Problema 2.9 - Ultrapassagem Segura *)

(* Dados *)
v = 80.0/3.6;
a = 3.0;
dRel = 30.0;

(* Calculo *)
t = Sqrt[2*dRel/a];
D = (v*t + dRel) + v*t;

(* Resultado *)
Print["t = ", NumberForm[N[t], {4, 2}], " s"];
Print["D minima = ", NumberForm[N[D], {5, 1}], " m"];
