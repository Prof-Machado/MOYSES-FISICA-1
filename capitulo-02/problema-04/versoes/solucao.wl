(* Problema 2.4 - Decolagem do Jato *)

(* Dados *)
v = 500/3.6;
a = 4.0;

(* Calculo *)
t = v/a;
d = v^2/(2*a);

(* Resultado *)
Print["t = ", NumberForm[N[t], {3, 1}], " s"];
Print["d = ", NumberForm[N[d], {5, 0}], " m"];
