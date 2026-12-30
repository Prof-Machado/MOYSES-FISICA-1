(* Problema 2.12 - Medindo g Com Dois Instantes *)

(* Dados (verificacao numerica com valores quaisquer) *)
g = 9.8;
v0 = 12.0;
z = 5.0;

(* Raizes de (g/2) t^2 - v0 t + z = 0 *)
raizes = Sort[t /. NSolve[(g/2) t^2 - v0 t + z == 0, t]];
t1 = raizes[[1]];
t2 = raizes[[2]];

(* Resultado *)
Print["t1 = ", NumberForm[t1, {10, 4}], " s, t2 = ", NumberForm[t2, {10, 4}],
  " s  ->  2z/(t1 t2) = ", NumberForm[2 z/(t1 t2), {10, 4}], " = g"];
